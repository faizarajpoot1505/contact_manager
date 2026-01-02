from django.urls import path
from .views import ContactListView, AddContactView, EditContactView, DeleteContactView


urlpatterns = [
    path('', ContactListView.as_view(), name='contact_list'),
    path('add/', AddContactView.as_view(), name='add_contact'),
    path('edit/<int:pk>/', EditContactView.as_view(), name='edit_contact'),
    path('delete/<int:pk>/', DeleteContactView.as_view(), name='delete_contact'),
]
