from django.urls import path, include
from .views import *

'''
End points:
------------ tags ------------
1) GET /tags/
return example: 
[
    {id: 0, label: "cars", color: "#ffffff"},
    ...
]

2) POST /tags/ TODO
3) DELETE /tags/ TODO

------------ products ------------
4) GET /products/
return example:
[
    { id: 1, name: "mobile", count: 24 },
    ...
]

5) POST /products/ TODO
6) PATCH /products/ TODO # modifies 
7) DELETE /products/ TODO 

------------ requirements ------------
8) GET /requirements/
return example:
[
    {
        id: 1,
        groupId: 1,
        importance: "must",
        title: "User can log in with BankID in mobile apps",
        description:
"Allow customers to log in using BankID in both iOS and Android apps.",
        tags: "Security, Mobile, UX",
        attachments: "login-flow-mobile.png, auth-sequence-mobile.pdf",
        architectureIds: [101],
        productIds: [1, 2, 3, 14, 13],
    }
]

'''

urlpatterns = [
]




