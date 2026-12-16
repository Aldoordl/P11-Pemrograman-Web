from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages


def home(request):
    return render(request, 'home.html')


# ---------------------------------------------------------------------
# [LANGKAH 2A] FUNGSI DAFTAR & MASUK (REGISTER + LOGIN)
# Aksi : Tempel fungsi daftar() dan masuk() tepat di bawah garis ini
# ---------------------------------------------------------------------


# ---------------------------------------------------------------------
# [LANGKAH 2B] HALAMAN TERKUNCI @login_required & LOGOUT
# Aksi : Tempel fungsi dashboard() dan keluar() tepat di bawah garis ini
# ---------------------------------------------------------------------
