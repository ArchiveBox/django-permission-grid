from typing import ClassVar

from django import forms
from django.template.loader import render_to_string


class PermissionWidget(forms.CheckboxSelectMultiple):
    """Use a `ModelMultipleChoiceField` named `permissions` for a group or `user_permissions` for a user’s direct
    permissions. Set the field’s queryset before validation to choose which permissions appear and which IDs
    Django accepts.

    ```python
    # Limit a new page editors group's choices to the flat pages app.
    form = GroupForm(instance=Group(name="Page editors"))
    allowed = Permission.objects.filter(content_type__app_label="flatpages")
    form.fields["permissions"].queryset = allowed.select_related("content_type")
    ```
    """

    def render(self, name, value, attrs=None, renderer=None):
        rows = {}
        actions = {"view": "View", "add": "Add", "change": "Edit", "delete": "Delete"}
        for _, options, _ in self.optgroups(name, self.format_value(value), attrs):
            for option in options:
                permission = option["value"].instance
                content = permission.content_type
                model = content.model_class()
                action = permission.codename.removesuffix(f"_{content.model}")
                label = actions.get(action, permission.name)
                row = rows.setdefault(
                    content.pk,
                    {
                        "model": str(model._meta.verbose_name_plural).capitalize() if model else content.model,
                        "app": content.app_label,
                        "options": [],
                    },
                )
                option.update(action=action, label=label)
                row["options"].append(option)
        for row in rows.values():
            row["options"].sort(key=lambda item: list(actions).index(item["action"]) if item["action"] in actions else len(actions))
        return render_to_string(
            "django_permission_grid/permissions.html",
            {"rows": sorted(rows.values(), key=lambda row: row["model"])},
        )

    class Media:
        css: ClassVar = {"all": ["django_permission_grid/permissions.css"]}
        js = ("django_permission_grid/permissions.js",)
