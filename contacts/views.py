
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Contact
from .forms import ContactForm

# List & Search Contacts

# def contact_list(request):

#     query = request.GET.get('q', '')
#     if query:
#         contacts = Contact.objects.filter(name__icontains=query)
#     else:
#         contacts = Contact.objects.all()
#     return render(request, 'contacts/contact_list.html', {'contacts': contacts, 'query': query})

# # Add Contact

# def add_contact(request):
#     if request.method == 'POST':
#         form = ContactForm(request.POST)
#         if form.is_valid():
#             form.save()
#             messages.success(request, 'Contact added successfully!')
#             return redirect('contact_list')
#         else:
#             messages.error(request, 'Error adding contact!')
#     else:
#         form = ContactForm()
#     return render(request, 'contacts/contact_form.html', {'form': form})

# # Edit Contact

# def edit_contact(request, pk):
#     contact = get_object_or_404(Contact, pk=pk)
#     if request.method == 'POST':
#         form = ContactForm(request.POST, instance=contact)
#         if form.is_valid():
#             form.save()
#             messages.success(request, 'Contact updated successfully!')
#             return redirect('contact_list')
#         else:
#             messages.error(request, 'Error updating contact!')
#     else:
#         form = ContactForm(instance=contact)
#     return render(request, 'contacts/contact_form.html', {'form': form})

# # Delete Contact

# def delete_contact(request, pk):
#     contact = get_object_or_404(Contact, pk=pk)
#     contact.delete()
#     messages.success(request, 'Contact deleted successfully!')
#     return redirect('contact_list')


class ContactListView(ListView):
    model = Contact
    template_name = 'contacts/contact_list.html'
    context_object_name = 'contacts'

    def get_queryset(self):
        search_text = self.request.GET.get('s', '')
        if search_text:
            return Contact.objects.filter(name__icontains=search_text)
        return Contact.objects.all()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_text'] = self.request.GET.get('s', '')
        return context


class AddContactView(CreateView):
    model = Contact
    fields = ['name', 'email', 'phone']
    templates_name = 'contacts/contact_form.html'
    success_url = reverse_lazy('contact_list')

    def form_valid(self, form):
        messages.success(self.request, 'contact added successfully!')
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(self.request, 'Error adding contact!')
        return super().form_invalid(form)
    
class EditContactView(UpdateView):
    model = Contact
    form_class = ContactForm
    templates_name = 'contact/contact_form.html'
    success_url = reverse_lazy('contact_list')

    def form_valid(self, form):
        messages.success(self.request, 'Contact Edit Successfully!')
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(self.request, 'Error editing Contact!')
        return super().form_invalid(form)
    
class DeleteContactView(DeleteView):
    model = Contact
    templates_name = 'contact/contact_confirm_delete.html'
    success_url = reverse_lazy('contact_list')

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Contact Deleted Sucessfully!')
        return super().delete(request, *args, **kwargs)
