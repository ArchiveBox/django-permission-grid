from django import forms
from django.contrib.auth.models import Group, Permission
from django.shortcuts import redirect, render
from django.urls import path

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


def permissions(request, pk):
    form = GroupForm(request.POST or None, instance=Group.objects.get(pk=pk))
    if form.is_valid():
        form.save()
        return redirect(request.path)
    return render(request, "group.html", {"form": form})


urlpatterns = [path("groups/<int:pk>/", permissions)]
