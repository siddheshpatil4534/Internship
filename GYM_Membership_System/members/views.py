from django.shortcuts import render

# Create your views here.
from django.shortcuts import get_object_or_404, redirect, render
from .forms import MemberForm
from .models import Member


def member_list(request):
    members = Member.objects.all()
    return render(request, "members/member_list.html", {"members": members})


def member_create(request):
    if request.method == "POST":
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("members:member_list")
    else:
        form = MemberForm()
    return render(request, "members/member_form.html", {"form": form, "title": "Add Member"})


def member_update(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == "POST":
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            return redirect("members:member_list")
    else:
        form = MemberForm(instance=member)
    return render(request, "members/member_form.html", {"form": form, "title": "Edit Member"})


def member_delete(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == "POST":
        member.delete()
        return redirect("members:member_list")
    return render(request, "members/member_confirm_delete.html", {"member": member})