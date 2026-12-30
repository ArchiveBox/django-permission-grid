"""### `django_permission_grid/permissions.html`

Render the field and `{{ form.media }}` in your [form template](tests/templates/group.html).
[`PermissionWidget`](#permissionwidget) builds `rows` for the [grid](django_permission_grid/templates/django_permission_grid/permissions.html)
with the model, app and checkbox options for each row.

With more than six rows, the browser shows a search box. Filtering hides rows while preserving their checked values
for the next form submission.
"""
