from typing import ClassVar

from django import forms
from django.template.loader import render_to_string


class PermissionWidget(forms.CheckboxSelectMultiple):
    """Use this widget on a `ModelMultipleChoiceField` backed by Django's `Permission` records.

    Django groups the current selection by model. Checking **All** toggles the four standard actions for that model.
    On submit, the field checks each selected permission ID against its queryset before your form saves changes.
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
