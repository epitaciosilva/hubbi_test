from hubbi_task.permission import BasePermission

VIEW_AUTOPART = "view_autopart"
ADD_AUTOPART = "add_autopart"
CHANGE_AUTOPART = "change_autopart"
DELETE_AUTOPART = "delete_autopart"


class AutoPartPermission(BasePermission):
    method_permissions = {
        "GET": VIEW_AUTOPART,
        "POST": ADD_AUTOPART,
        "PUT": CHANGE_AUTOPART,
        "PATCH": CHANGE_AUTOPART,
        "DELETE": DELETE_AUTOPART,
    }
