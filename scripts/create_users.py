import argparse
import os


def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hubbi_task.settings')
    try:
        import django
        django.setup()
    except Exception as exc:
        raise SystemExit(f"Failed to setup Django: {exc}")

    from django.contrib.auth import get_user_model
    from django.contrib.auth.models import Group, Permission
    from django.contrib.contenttypes.models import ContentType

    from autoparts.models import AutoPart

    parser = argparse.ArgumentParser(description="Create admin and viewer users/groups")
    parser.add_argument('--admin-password', default='adminpass', help='Password for admin user')
    parser.add_argument('--viewer-password', default='viewerpass', help='Password for viewer user')
    parser.add_argument('--no-superuser', dest='superuser', action='store_false', help="Don't make admin a superuser")
    parser.set_defaults(superuser=True)
    args = parser.parse_args()

    User = get_user_model()

    # Create groups
    admin_group, _ = Group.objects.get_or_create(name='admin')
    viewer_group, _ = Group.objects.get_or_create(name='viewer')

    # Assign permissions for AutoPart if available
    if AutoPart is not None:
        ct = ContentType.objects.get_for_model(AutoPart)
        # expected permission codenames
        perm_codenames = ['add_autopart', 'change_autopart', 'delete_autopart', 'view_autopart']
        perms = list(Permission.objects.filter(content_type=ct, codename__in=perm_codenames))

        if perms:
            # admin gets all perms
            admin_group.permissions.set(perms)
            # viewer gets only view
            try:
                view_perm = Permission.objects.get(content_type=ct, codename='view_autopart')
                viewer_group.permissions.add(view_perm)
            except Permission.DoesNotExist:
                print('Warning: view_autopart permission not found')
        else:
            print('Warning: No AutoPart permissions found. Did you run migrations?')
    else:
        print('Warning: AutoPart model not importable. Are apps configured?')

    # Create or update admin user
    admin_user, created = User.objects.get_or_create(username='admin', defaults={'is_staff': True})
    if created:
        admin_user.set_password(args.admin_password)
        admin_user.is_staff = True
        admin_user.is_superuser = bool(args.superuser)
        admin_user.save()
        admin_group.user_set.add(admin_user)
        print("Created admin user 'admin'")
    else:
        # update password and flags
        admin_user.set_password(args.admin_password)
        admin_user.is_staff = True
        if args.superuser:
            admin_user.is_superuser = True
        admin_user.save()
        admin_group.user_set.add(admin_user)
        print("Updated existing user 'admin'")

    # Create or update viewer user
    viewer_user, created = User.objects.get_or_create(username='viewer', defaults={'is_staff': False})
    if created:
        viewer_user.set_password(args.viewer_password)
        viewer_user.is_staff = False
        viewer_user.is_superuser = False
        viewer_user.save()
        viewer_group.user_set.add(viewer_user)
        print("Created viewer user 'viewer'")
    else:
        viewer_user.set_password(args.viewer_password)
        viewer_user.is_staff = False
        viewer_user.is_superuser = False
        viewer_user.save()
        viewer_group.user_set.add(viewer_user)
        print("Updated existing user 'viewer'")


if __name__ == '__main__':
    main()
