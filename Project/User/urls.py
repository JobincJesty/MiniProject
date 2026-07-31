from django.urls import path,include
from User import views
app_name='User'

urlpatterns=[
        path('HomePage/',views.HomePage, name="HomePage"),

        path('Myprofile/',views.Myprofile,name="Myprofile"),
        path('Editprofile/',views.Editprofile,name="Editprofile"),
        path('Changepassword/',views.Changepassword,name="Changepassword"),

        path('Tool/',views.Tool,name="Tool"),
        path('Viewtools/',views.Viewtools,name="Viewtools"),
        path('Rentdetails/<int:tid>',views.Rentdetails,name="Rentdetails"),
        path('bookmark/<int:tid>',views.bookmark,name="bookmark"),
        path('Viewbookmarks/',views.Viewbookmarks,name="Viewbookmarks"),
        path('deletebookmark/<int:did>',views.deletebookmark,name="deletebookmark"),
        path('deletetool/<int:did>',views.deletetool,name="deletetool"),
        path('edittool/<int:eid>',views.edittool,name="edittool"),
        path('Gallery/<int:tid>',views.Gallery,name="Gallery"),
        path('Mybooking/',views.Mybooking,name="Mybooking"),
        path('Viewbooking/',views.Viewbooking,name="Viewbooking"),
        path('acceptbooking/<int:acc_id>',views.acceptbooking,name="acceptbooking"),
        path('rejectbooking/<int:rej_id>',views.rejectbooking,name="rejectbooking"),
        path('Complaint/',views.Complaint,name="Complaint"),

        path('rating/<int:mid>',views.rating,name="rating"),  
        path('ajaxstar/',views.ajaxstar,name="ajaxstar"),
        path('starrating/',views.starrating,name="starrating"),

        path('chatpage/<int:id>',views.chatpage,name="chatpage"),
        path('ajaxchat/',views.ajaxchat,name="ajaxchat"),
        path('ajaxchatview/',views.ajaxchatview,name="ajaxchatview"),
        path('clearchat/',views.clearchat,name="clearchat"),
]