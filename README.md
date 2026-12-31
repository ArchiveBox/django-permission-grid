# django-permission-grid

[![Tests](https://github.com/ArchiveBox/django-permission-grid/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/ArchiveBox/django-permission-grid/actions/workflows/tests.yml)
![Django 5.2+](https://img.shields.io/badge/Django-5.2%2B-0C4B33?logo=django&logoColor=white)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-306998?logo=python&logoColor=white)

🔐 Display Django permissions as a grid with one row per model, the kind of record a user can work with. Administrators can review which actions a user or group can take without scanning a long list of individual permissions.

![The Editors group can view, add and edit flat pages and view sites. Delete stays unchecked.](https://raw.githubusercontent.com/ArchiveBox/django-permission-grid/main/docs/images/permissions.png)

1. **Install**

   ```sh
   uv add git+https://github.com/ArchiveBox/django-permission-grid.git
   ```

2. **`settings.py`**

   ```python
   INSTALLED_APPS += ["django_permission_grid"]
   ```

3. **`forms.py`**

   ```python
   from django import forms
   from django.contrib.auth.models import Group, Permission
   from django_permission_grid.widgets import PermissionWidget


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

4. **[Form template](https://github.com/ArchiveBox/django-permission-grid/blob/main/tests/templates/group.html) · page head**

   ```django
   {{ form.media }}
   ```

5. **Form body**

   ```django
   {% csrf_token %}
   {{ form.permissions.errors }}
   {{ form.permissions }}
   ```

```mermaid
flowchart LR
    A["Allowed permissions"] --> B["Group by model"] --> C["Choose actions"] --> D["Validate selection"]
```

- The field’s `queryset` limits which permissions the administrator can grant.
- With more than six models, search by model, app or action. Hidden rows keep their selections.

![All four built-in Flat pages permissions checked with All](https://raw.githubusercontent.com/ArchiveBox/django-permission-grid/main/docs/images/all.png)

**All** toggles View, Add, Edit and Delete together. A dash indicates a partial selection. Custom permissions stay independent.

<img src="https://raw.githubusercontent.com/ArchiveBox/django-permission-grid/main/docs/images/search.png" alt="Searching for flat on a phone shows three selected actions and Delete unchecked" width="390">

[Django permissions](https://docs.djangoproject.com/en/5.2/topics/auth/default/#permissions-and-authorization) · django-guardian ([PyPI](https://pypi.org/project/django-guardian/), [GitHub](https://github.com/django-guardian/django-guardian))

## API Reference

[`django_permission_grid/permissions.html`](#django_permission_gridpermissionshtml) · [`PermissionWidget`](#permissionwidget)

### `django_permission_grid/permissions.html`

Render the field and `{{ form.media }}` in your [form template](https://github.com/ArchiveBox/django-permission-grid/blob/main/tests/templates/group.html).
[`PermissionWidget`](#permissionwidget) builds `rows` for the [grid](https://github.com/ArchiveBox/django-permission-grid/blob/main/django_permission_grid/templates/django_permission_grid/permissions.html)
with the model, app and checkbox options for each row.

With more than six rows, the browser shows a search box. Filtering hides rows while preserving their checked values
for the next form submission.

### `PermissionWidget`

[`from django_permission_grid.widgets import PermissionWidget`](https://github.com/ArchiveBox/django-permission-grid/blob/main/django_permission_grid/widgets.py#L7)

Use this widget on a `ModelMultipleChoiceField` backed by Django's `Permission` records.

Django groups the current selection by model. Checking **All** toggles the four standard actions for that model.
On submit, the field checks each selected permission ID against its queryset before your form saves changes.
