from django.urls import path,include
from Admin import views
app_name = 'Admin'

urlpatterns = [
    path('HomePage/',views.HomePage, name="HomePage"),

    path('Viewcomplaint/',views.Viewcomplaint, name="Viewcomplaint"),
    path('Repliedcomplaints/',views.Repliedcomplaints, name="Repliedcomplaints"),

    path('Reply/<int:rid>',views.Reply, name="Reply"),

    path('District/',views.District, name="District"),
    path('deletedis/<int:did>',views.deletedis, name="deletedis"),
    path('editdis/<int:eid>',views.editdis, name="editdis"),

    path('Category/',views.Category, name="Category"),
    path('deletecat/<int:did>',views.deletecat, name="deletecat"),
    path('editcat/<int:eid>',views.editcat, name="editcat"),

    path('AdminRegistration/',views.AdminRegistration, name="AdminRegistration"),
    path('deleteadmin/<int:did>',views.deleteadmin, name="deleteadmin"),
    path('editadmin/<int:eid>',views.editadmin, name="editadmin"),

    path('Tags/',views.Tags, name="Tags"),
    path('deletetag/<int:did>',views.deletetag, name="deletetag"),
    path('edittag/<int:eid>',views.edittag, name="edittag"),
]
