

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import RegisterForm
from django.contrib.auth import authenticate, login
from django.contrib.auth import logout

def register(request):
    # If the form was submitted
    if request.method == "POST":
        # Fill the form with user input
        form = RegisterForm(request.POST)

        # Check if form data is valid
        if form.is_valid():
            # Create a new user in the database
            User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )

            # Show success message
            messages.success(
                request,
                f"New user {form.cleaned_data['username']} is registered successfully!"
            )

            # Redirect user to home page
            return redirect('videos:home')

        # If form is not valid, Django automatically includes errors in the form

    else:
        # If request is GET, show an empty form
        form = RegisterForm()

    # Render the register page and send the form to the template
    return render(request, 'accounts/register.html', {'form': form})
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password) # type: ignore

        if user is not None:
            login(request, user)
            return redirect('videos:home')
        else:
            messages.error(request, "Invalid username or password!")

    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)
    return redirect('videos:home')




