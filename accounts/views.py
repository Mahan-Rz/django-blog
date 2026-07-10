from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.views.generic.edit import FormView
from django.contrib.auth import login
from django.urls import reverse_lazy

class TailwindAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'w-full rounded-2xl border border-slate-700 bg-slate-950 px-4 py-3 text-slate-100 placeholder:text-slate-500 focus:border-violet-400 focus:outline-none'
            })

class TailwindUserCreationForm(UserCreationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'w-full rounded-2xl border border-slate-700 bg-slate-950 px-4 py-3 text-slate-100 placeholder:text-slate-500 focus:border-violet-400 focus:outline-none'
        })
        self.fields['password1'].widget.attrs.update({
            'class': 'w-full rounded-2xl border border-slate-700 bg-slate-950 px-4 py-3 text-slate-100 placeholder:text-slate-500 focus:border-violet-400 focus:outline-none'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'w-full rounded-2xl border border-slate-700 bg-slate-950 px-4 py-3 text-slate-100 placeholder:text-slate-500 focus:border-violet-400 focus:outline-none'
        })

class Login(LoginView):
    template_name = 'post/login.html'
    form_class = TailwindAuthenticationForm
    redirect_authenticated_user = True

class Logout(LogoutView):
    next_page = reverse_lazy('login')

class Signup(FormView):
    template_name = 'post/signup.html'
    form_class = TailwindUserCreationForm
    redirect_authenticated_user = True
    success_url = reverse_lazy('post_list')

    def form_valid(self, form):
     user = form.save()
     if user is not None:
        login(self.request, user)
     return super(Signup, self).form_valid(form)
