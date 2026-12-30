# django-permission-widget

Edit Django permissions by model. Choose individual actions or use **All** to toggle View, Add, Edit and Delete together. Custom permissions stay independent.

![Django group permissions grouped by model](docs/images/permissions.png)

```sh
uv add git+https://github.com/ArchiveBox/django-permission-widget.git
```

Add `"django_permission_widget"` to `INSTALLED_APPS` and render `{{ form.media }}` and `{{ form.permissions }}` in your template.

```python
from django import forms
from django.contrib.auth.models import Group, Permission
from django_permission_widget.widgets import PermissionWidget


class GroupForm(forms.ModelForm):
    permissions = forms.ModelMultipleChoiceField(
        queryset=Permission.objects.select_related("content_type"),
        widget=PermissionWidget,
        required=False,
    )

    class Meta:
        model = Group
        fields = ("permissions",)
```

With more than six models, search by model, app or action. Filtering keeps your selections across all rows.

<img src="docs/images/search.png" alt="Finding flat page permissions on a phone" width="390">
