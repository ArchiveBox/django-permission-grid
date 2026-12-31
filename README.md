# django-permission-grid

[![Tests](https://github.com/ArchiveBox/django-permission-grid/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/ArchiveBox/django-permission-grid/actions/workflows/tests.yml)
![Django 5.2+](https://img.shields.io/badge/Django-5.2%2B-0C4B33?logo=django&logoColor=white)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-306998?logo=python&logoColor=white)

🔐 **Edit user and group permissions in a Django form.** Each row shows one type of record, such as a page or a site. Compare what an editor can do across the whole site before saving.

- **View, Add, Edit, Delete** appear in the same order for each model. **Edit** corresponds to Django’s `change` permission.
- **All** appears when the row includes all four standard actions and toggles them together. A dash shows a partial selection. Custom permissions stay independent.
- **Find a model or action** searches model names, app labels and actions when the grid has more than six rows. Checked permissions stay selected while you search.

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
   <form method="post">
       {% csrf_token %}
       {{ form.permissions.errors }}
       {{ form.permissions }}
       <button type="submit">Save permissions</button>
   </form>
   ```

6. **[Edit an existing group](https://github.com/ArchiveBox/django-permission-grid/blob/main/tests/urls.py)** · inside a view authorized to manage the group

   ```python
   form = GroupForm(request.POST or None, instance=group)
   if form.is_valid():
       form.save()
   ```

![All four built-in Flat pages permissions checked with All](https://raw.githubusercontent.com/ArchiveBox/django-permission-grid/main/docs/images/all.png)

For the Editors group, check **All** on Flat pages and clear **Delete**. Search for Sites and check **View**. Save both changes together.

<img src="https://raw.githubusercontent.com/ArchiveBox/django-permission-grid/main/docs/images/search.png" alt="Searching for flat on a phone shows three selected actions and Delete unchecked" width="390">

[Django permissions](https://docs.djangoproject.com/en/5.2/topics/auth/default/#permissions-and-authorization) · django-guardian ([PyPI](https://pypi.org/project/django-guardian/), [GitHub](https://github.com/django-guardian/django-guardian))

[ArchiveBox user and group forms](https://github.com/ArchiveBox/ArchiveBox/blob/dev/archivebox/core/admin_users.py)

## API Reference

[`django_permission_grid/permissions.html`](#django_permission_gridpermissionshtml) · [`PermissionWidget`](#permissionwidget)

### `django_permission_grid/permissions.html`

The [grid](https://github.com/ArchiveBox/django-permission-grid/blob/main/django_permission_grid/templates/django_permission_grid/permissions.html) shows the app label below each model name. The [form template](https://github.com/ArchiveBox/django-permission-grid/blob/main/tests/templates/group.html) includes `{{ form.media }}` for search and the **All** shortcut.

### `PermissionWidget`

[`from django_permission_grid.widgets import PermissionWidget`](https://github.com/ArchiveBox/django-permission-grid/blob/main/django_permission_grid/widgets.py#L7)

Use a `ModelMultipleChoiceField` named `permissions` for a group or `user_permissions` for a user’s direct permissions. Set the field’s queryset before validation to choose which permissions appear and which IDs Django accepts.

```python
# Limit a new page editors group's choices to the flat pages app.
form = GroupForm(instance=Group(name="Page editors"))
allowed = Permission.objects.filter(content_type__app_label="flatpages")
form.fields["permissions"].queryset = allowed.select_related("content_type")
```
