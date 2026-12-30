# django-permission-widget

[![Tests](https://github.com/ArchiveBox/django-permission-widget/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/ArchiveBox/django-permission-widget/actions/workflows/tests.yml)
![Django 5.2+](https://img.shields.io/badge/Django-5.2%2B-0C4B33?logo=django&logoColor=white)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-306998?logo=python&logoColor=white)

🔐 An editor needs to publish new pages and fix existing ones. Should they also be able to delete them? A handful of permissions fit in a simple checkbox list. For larger projects, this widget groups permissions by **model**, the kind of record a person can work with. An administrator can review all four standard actions in one row.

![The Editors group can view, add and edit flat pages and view sites. Delete stays unchecked.](docs/images/permissions.png)

```sh
uv add git+https://github.com/ArchiveBox/django-permission-widget.git
```

```mermaid
flowchart LR
    A["Allowed permissions"] --> B["Group by model"] --> C["Choose actions"] --> D["Validate selection"]
```

Add `"django_permission_widget"` to `INSTALLED_APPS` in `settings.py`. In `forms.py`, create a form for editing a group’s permissions. A group gives its members the permissions you select here.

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

The field’s `queryset` determines which permissions the form will accept. Limit it to the permissions the signed-in administrator may grant. Pass the existing group as `instance` when creating the form, include `{{ form.media }}` in the page head and render `{{ form.permissions }}` inside the [form template](tests/templates/group.html).

Choose **All** in the Flat pages row to select View, Add, Edit and Delete together. Custom permissions stay independent.

![All four built-in Flat pages permissions checked with All](docs/images/all.png)

Now clear **Delete**. The dash in **All** indicates a partial selection. With more than six models, you can search by model, app or action. Hidden rows keep their selections when you save.

<img src="docs/images/search.png" alt="Searching for flat on a phone shows three selected actions and Delete unchecked" width="390">

[Django’s permissions guide](https://docs.djangoproject.com/en/5.2/topics/auth/default/#permissions-and-authorization) covers the standard actions, and [ArchiveBox’s user admin](https://github.com/ArchiveBox/ArchiveBox/blob/dev/archivebox/core/admin_users.py) shows how to attach the widget to an admin form. For permissions on individual records, see [django-guardian on PyPI](https://pypi.org/project/django-guardian/) and [GitHub](https://github.com/django-guardian/django-guardian).
