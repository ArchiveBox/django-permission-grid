import os
from pathlib import Path

from django.contrib.auth.models import Group, Permission
from playwright.sync_api import expect, sync_playwright
from urls import GroupForm


def test_permission_queryset(db, django_assert_num_queries):
    allowed = Permission.objects.filter(content_type__app_label="flatpages").select_related("content_type")
    form = GroupForm({"permissions": [Permission.objects.get(codename="delete_user").pk]})
    form.fields["permissions"].queryset = allowed
    assert not form.is_valid()
    assert form.has_error("permissions", "invalid_choice")
    with django_assert_num_queries(1):
        html = str(form["permissions"])
    assert 'type="search"' not in html
    assert html.count('name="permissions"') == 4


def test_group_permissions(live_server):
    group = Group.objects.create(name="Editors")
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page(viewport={"width": 728, "height": 548})
        assert page.goto(f"{live_server.url}/groups/{group.pk}/").ok
        pages = page.get_by_role("group", name="Flat pages")
        sites = page.get_by_role("group", name="Sites")
        sites.get_by_label("View").check()
        pages.get_by_label("All").check()
        expect(pages.get_by_role("checkbox", checked=True)).to_have_count(5)
        if output := os.getenv("SCREENSHOT_DIR"):
            folder = Path(output)
            folder.mkdir(parents=True, exist_ok=True)
            page.mouse.move(0, 0)
            pages.screenshot(path=folder / "all.png")
        pages.get_by_label("Delete").uncheck()
        expect(pages.get_by_label("All")).to_have_js_property("indeterminate", True)
        search = page.get_by_role("searchbox")
        search.fill("SITES")
        search.press("Enter")
        expect(pages).to_be_hidden()
        expect(sites.get_by_label("View")).to_be_checked()
        page.get_by_role("button", name="Save permissions").click()
        expect(search).to_have_value("")
        expect(pages.get_by_label("Edit")).to_be_checked()
        expect(sites.get_by_label("View")).to_be_checked()
        if output:
            page.mouse.move(0, 0)
            page.screenshot(path=folder / "permissions.png", full_page=True)
        page.set_viewport_size({"width": 390, "height": 268})
        search.fill("flat")
        expect(page.get_by_role("group")).to_have_count(1)
        expect(pages.get_by_label("All")).to_have_js_property("indeterminate", True)
        if output:
            page.screenshot(path=folder / "search.png", full_page=True)
        browser.close()
    assert set(group.permissions.values_list("codename", flat=True)) == {"view_flatpage", "add_flatpage", "change_flatpage", "view_site"}
