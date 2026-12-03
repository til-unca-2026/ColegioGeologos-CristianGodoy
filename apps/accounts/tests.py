from django.contrib.auth import get_user_model
from django.contrib.auth.tokens import default_token_generator
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode


class AuthenticationViewsTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.user = user_model.objects.create_user(
            username="geologo",
            password="ClaveSegura123!",
            must_change_password=False,
        )

    def test_login_page_uses_custom_template(self):
        response = self.client.get(reverse("accounts:login"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "accounts/login.html")

    def test_authenticated_user_without_photo_sees_uppercase_initials(self):
        self.user.first_name = "Ana"
        self.user.last_name = "Pérez"
        self.user.save()
        self.client.force_login(self.user)

        response = self.client.get(reverse("home"))

        self.assertRegex(response.content.decode(), r">\s*A\s*P\s*</span>")

    def test_valid_credentials_log_in_and_redirect_home(self):
        response = self.client.post(
            reverse("accounts:login"),
            {"username": self.user.username, "password": "ClaveSegura123!"},
        )

        self.assertRedirects(response, reverse("home"))
        self.assertTrue(response.wsgi_request.user.is_authenticated)

    def test_invalid_credentials_show_flash_message(self):
        response = self.client.post(
            reverse("accounts:login"),
            {"username": self.user.username, "password": "incorrecta"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            "Por favor introduzca un nombre de usuario y una contraseña correctos.",
        )

    def test_logout_redirects_home_and_shows_flash_message(self):
        self.client.force_login(self.user)

        response = self.client.post(reverse("accounts:logout"), follow=True)

        self.assertRedirects(response, reverse("home"))
        self.assertContains(response, "Cerraste sesión correctamente.")
        self.assertFalse(response.wsgi_request.user.is_authenticated)


class DashboardViewTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.user = user_model.objects.create_user(
            username="geologo",
            password="ClaveSegura123!",
            must_change_password=False,
        )

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse("accounts:dashboard"))
        self.assertRedirects(response, f"{reverse('accounts:login')}?next={reverse('accounts:dashboard')}")

    def test_dashboard_authenticated_user_access(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("accounts:dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "accounts/dashboard.html")
        self.assertContains(response, "Mi Perfil y Autogestión")
        self.assertContains(response, self.user.username)

    def test_dashboard_superuser_sees_admin_sections(self):
        self.user.is_superuser = True
        self.user.save()
        self.client.force_login(self.user)
        response = self.client.get(reverse("accounts:dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Matriculados")
        self.assertContains(response, "Usuarios")
        self.assertContains(response, "Comisiones")

    def test_dashboard_user_with_permission_sees_assigned_section(self):
        from django.contrib.auth.models import Permission
        perm = Permission.objects.get(codename="view_user", content_type__app_label="accounts")
        self.user.user_permissions.add(perm)
        self.client.force_login(self.user)
        response = self.client.get(reverse("accounts:dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Usuarios")


class PasswordRecoveryTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="matriculado",
            email="matriculado@example.com",
            password="Temporal123!",
            must_change_password=True,
        )

    def test_password_reset_page_and_email(self):
        response = self.client.post(
            reverse("accounts:password_reset"),
            {"email": self.user.email},
        )

        self.assertRedirects(response, reverse("accounts:password_reset_done"))
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn("password-reset", mail.outbox[0].body)

    def test_must_change_password_redirects_other_pages(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse("home"))

        self.assertRedirects(response, reverse("accounts:password_change"))

    def test_password_change_clears_mandatory_flag(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse("accounts:password_change"),
            {
                "old_password": "Temporal123!",
                "new_password1": "NuevaClaveSegura123!",
                "new_password2": "NuevaClaveSegura123!",
            },
        )

        self.assertRedirects(response, reverse("home"))
        self.user.refresh_from_db()
        self.assertFalse(self.user.must_change_password)

    def test_password_reset_clears_mandatory_flag(self):
        uid = urlsafe_base64_encode(force_bytes(self.user.pk))
        token = default_token_generator.make_token(self.user)

        confirm_url = reverse("accounts:password_reset_confirm", args=[uid, token])
        self.client.get(confirm_url)
        response = self.client.post(
            reverse("accounts:password_reset_confirm", args=[uid, "set-password"]),
            {
                "new_password1": "NuevaClaveSegura456!",
                "new_password2": "NuevaClaveSegura456!",
            },
        )

        self.assertRedirects(response, reverse("accounts:password_reset_complete"))
        self.user.refresh_from_db()
        self.assertFalse(self.user.must_change_password)


class UserManagementViewsTests(TestCase):
    def setUp(self):
        from django.contrib.auth.models import Group, Permission
        user_model = get_user_model()

        self.group_admin, _ = Group.objects.get_or_create(name="Administradores")
        self.group_colab, _ = Group.objects.get_or_create(name="Colaboradores")
        self.group_matr, _ = Group.objects.get_or_create(name="Matriculados")

        self.admin_user = user_model.objects.create_superuser(
            username="admin_super",
            email="admin@example.com",
            password="AdminPassword123!",
            must_change_password=False,
        )

        self.regular_user = user_model.objects.create_user(
            username="usuario_comun",
            email="comun@example.com",
            password="UserPassword123!",
            must_change_password=False,
        )

    def test_user_create_requires_add_user_permission(self):
        self.client.force_login(self.regular_user)
        response = self.client.get(reverse("accounts:user_create"))
        self.assertEqual(response.status_code, 403)

    def test_user_create_view_accessible_by_admin(self):
        self.client.force_login(self.admin_user)
        response = self.client.get(reverse("accounts:user_create"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "accounts/user_form.html")
        self.assertContains(response, "Crear nuevo usuario")
        self.assertContains(response, "Administradores")
        self.assertContains(response, "Colaboradores")
        self.assertContains(response, "Matriculados")

    def test_user_create_post_success_assigns_group_and_redirects(self):
        self.client.force_login(self.admin_user)
        data = {
            "username": "nuevo_colaborador",
            "email": "colaborador@example.com",
            "first_name": "Juan",
            "last_name": "Perez",
            "password": "PasswordTemporal123!",
            "group": self.group_colab.pk,
            "dni": "35123456",
            "cuil_cuit": "20-35123456-8",
            "fecha_nacimiento": "1990-05-15",
            "lugar_nacimiento": "San Fernando del Valle de Catamarca",
            "nacionalidad": "AR",
            "phone": "+543834111222",
            "domicilio_real_calle": "San Martin",
            "domicilio_real_numero": "550",
            "domicilio_real_piso_depto": "1 B",
            "domicilio_real_localidad": "San Fernando del Valle",
            "domicilio_real_provincia": "Catamarca",
            "domicilio_real_pais": "AR",
            "domicilio_real_cp": "4700",
            "publicar_email": "on",
            "publicar_telefono": "on",
            "must_change_password": "on",
            "is_active": "on",
        }
        response = self.client.post(reverse("accounts:user_create"), data)
        self.assertRedirects(response, f"{reverse('accounts:dashboard')}?tab=admin_usuarios")

        User = get_user_model()
        new_user = User.objects.get(username="nuevo_colaborador")
        self.assertEqual(new_user.email, "colaborador@example.com")
        self.assertEqual(new_user.dni, "35123456")
        self.assertEqual(new_user.cuil_cuit, "20-35123456-8")
        self.assertEqual(str(new_user.fecha_nacimiento), "1990-05-15")
        self.assertEqual(new_user.domicilio_real_calle, "San Martin")
        self.assertFalse(new_user.publicar_email)  # Privacidad por defecto: nace privado
        self.assertFalse(new_user.publicar_telefono)
        self.assertTrue(new_user.must_change_password)
        self.assertTrue(new_user.is_active)
        self.assertFalse(new_user.is_staff)  # REGLA: Nunca es staff
        self.assertEqual(new_user.creado_por, self.admin_user)
        self.assertIn(self.group_colab, new_user.groups.all())
        self.assertTrue(new_user.check_password("PasswordTemporal123!"))

    def test_user_edit_requires_change_user_permission(self):
        self.client.force_login(self.regular_user)
        response = self.client.get(reverse("accounts:user_edit", args=[self.regular_user.pk]))
        self.assertEqual(response.status_code, 403)

    def test_user_edit_view_accessible_by_admin(self):
        self.client.force_login(self.admin_user)
        response = self.client.get(reverse("accounts:user_edit", args=[self.regular_user.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "accounts/user_form.html")
        self.assertContains(response, f"Editar usuario: {self.regular_user.username}")

    def test_user_edit_post_success_updates_group_and_data(self):
        self.client.force_login(self.admin_user)
        data = {
            "username": self.regular_user.username,
            "email": "comun_modificado@example.com",
            "first_name": "NombreModificado",
            "last_name": "ApellidoModificado",
            "group": self.group_matr.pk,
            "dni": "40987654",
            "cuil_cuit": "20-40987654-7",
            "fecha_nacimiento": "1995-10-20",
            "lugar_nacimiento": "Andalgalá, Catamarca",
            "nacionalidad": "AR",
            "phone": "+543834999888",
            "domicilio_real_calle": "Rivadavia",
            "domicilio_real_numero": "120",
            "domicilio_real_localidad": "Andalgalá",
            "domicilio_real_provincia": "Catamarca",
            "domicilio_real_pais": "AR",
            "domicilio_real_cp": "4740",
            "is_active": "on",
        }
        response = self.client.post(reverse("accounts:user_edit", args=[self.regular_user.pk]), data)
        self.assertRedirects(response, f"{reverse('accounts:dashboard')}?tab=admin_usuarios")

        self.regular_user.refresh_from_db()
        self.assertEqual(self.regular_user.email, "comun_modificado@example.com")
        self.assertEqual(self.regular_user.first_name, "NombreModificado")
        self.assertEqual(self.regular_user.dni, "40987654")
        self.assertFalse(self.regular_user.is_staff)  # REGLA: Nunca es staff
        self.assertEqual(self.regular_user.modificado_por, self.admin_user)
        self.assertIn(self.group_matr, self.regular_user.groups.all())


class MembresiaComisionModelTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.user = user_model.objects.create_user(
            username="vocal1",
            password="Password123!",
            first_name="Carlos",
            last_name="Gomez",
        )

    def test_crear_membresia_y_vigencia(self):
        from datetime import date, timedelta
        from apps.accounts.models import MembresiaComision

        hoy = date.today()
        membresia = MembresiaComision.objects.create(
            usuario=self.user,
            comision=MembresiaComision.Comision.DIRECTIVA,
            cargo=MembresiaComision.Cargo.PRESIDENTE,
            fecha_desde=hoy - timedelta(days=30),
            fecha_hasta=hoy + timedelta(days=365),
        )
        self.assertTrue(membresia.es_vigente)
        self.assertIn("Presidente", str(membresia))
        self.assertEqual(self.user.cargos.count(), 1)


class MembresiaComisionDashboardViewsTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.admin = user_model.objects.create_superuser(
            username="admin_comision",
            password="AdminPassword123!",
            must_change_password=False,
        )
        self.geologo = user_model.objects.create_user(
            username="geologo_miembro",
            password="UserPassword123!",
            first_name="Laura",
            last_name="Fernandez",
            must_change_password=False,
        )

    def test_dashboard_muestra_tab_comision_para_admin(self):
        self.client.force_login(self.admin)
        response = self.client.get(f"{reverse('accounts:dashboard')}?tab=admin_comision")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Cargos y Comisiones")
        self.assertContains(response, "Asignar Cargo")

    def test_crear_membresia_desde_dashboard(self):
        from datetime import date
        from apps.accounts.models import MembresiaComision
        self.client.force_login(self.admin)

        data = {
            "usuario": self.geologo.pk,
            "comision": "DIRECTIVA",
            "cargo": "TESORERO",
            "fecha_desde": "2026-01-01",
            "fecha_hasta": "2028-01-01",
        }
        response = self.client.post(reverse("accounts:comision_create"), data)
        self.assertRedirects(response, f"{reverse('accounts:dashboard')}?tab=admin_comision")

        membresia = MembresiaComision.objects.get(usuario=self.geologo)
        self.assertEqual(membresia.cargo, "TESORERO")
        self.assertEqual(membresia.creado_por, self.admin)
        self.assertTrue(membresia.es_vigente)

    def test_finalizar_mandato_comision_desde_dashboard(self):
        from datetime import date
        from apps.accounts.models import MembresiaComision
        membresia = MembresiaComision.objects.create(
            usuario=self.geologo,
            comision="DIRECTIVA",
            cargo="SECRETARIO",
            fecha_desde=date(2025, 1, 1),
            fecha_hasta=date(2027, 1, 1),
        )
        self.client.force_login(self.admin)
        response = self.client.post(reverse("accounts:comision_finalizar", args=[membresia.pk]))
        self.assertRedirects(response, f"{reverse('accounts:dashboard')}?tab=admin_comision")

        membresia.refresh_from_db()
        self.assertEqual(membresia.fecha_hasta, timezone.now().date())
        self.assertEqual(membresia.modificado_por, self.admin)

    def test_usuario_puede_actualizar_su_propio_perfil_desde_dashboard(self):
        self.client.force_login(self.geologo)
        data = {
            "email": "laura.nueva@example.com",
            "phone": "+543834112233",
            "publicar_email": "on",
            "publicar_telefono": "on",
            "domicilio_real_calle": "Av. Belgrano",
            "domicilio_real_numero": "450",
            "domicilio_real_piso_depto": "1 A",
            "domicilio_real_localidad": "San Fernando del Valle de Catamarca",
            "domicilio_real_provincia": "Catamarca",
            "domicilio_real_pais": "AR",
            "domicilio_real_cp": "4700",
        }
        response = self.client.post(reverse("accounts:dashboard"), data)
        self.assertRedirects(response, f"{reverse('accounts:dashboard')}?tab=perfil")

        self.geologo.refresh_from_db()
        self.assertEqual(self.geologo.email, "laura.nueva@example.com")
        self.assertEqual(str(self.geologo.phone), "+543834112233")
        self.assertTrue(self.geologo.publicar_email)
        self.assertTrue(self.geologo.publicar_telefono)
        self.assertEqual(self.geologo.domicilio_real_calle, "Av. Belgrano")
        self.assertEqual(self.geologo.domicilio_real_localidad, "San Fernando del Valle de Catamarca")
        self.assertEqual(self.geologo.modificado_por, self.geologo)


class AutoridadesPublicViewTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        from django.utils import timezone
        import datetime
        self.hoy = timezone.now().date()

        self.user1 = user_model.objects.create_user(
            username="presidente_user",
            first_name="Carlos",
            last_name="Gómez",
            password="pass",
            must_change_password=False,
        )
        self.user2 = user_model.objects.create_user(
            username="secretario_user",
            first_name="Ana",
            last_name="Martínez",
            password="pass",
            must_change_password=False,
        )
        self.user_ex = user_model.objects.create_user(
            username="ex_user",
            first_name="Pedro",
            last_name="Antiguo",
            password="pass",
            must_change_password=False,
        )

        from apps.accounts.models import MembresiaComision
        # Miembro vigente presidente
        MembresiaComision.objects.create(
            usuario=self.user1,
            comision=MembresiaComision.Comision.DIRECTIVA,
            cargo=MembresiaComision.Cargo.PRESIDENTE,
            fecha_desde=self.hoy - datetime.timedelta(days=100),
            fecha_hasta=self.hoy + datetime.timedelta(days=365),
        )
        # Miembro vigente secretario
        MembresiaComision.objects.create(
            usuario=self.user2,
            comision=MembresiaComision.Comision.DIRECTIVA,
            cargo=MembresiaComision.Cargo.SECRETARIO,
            fecha_desde=self.hoy - datetime.timedelta(days=100),
            fecha_hasta=self.hoy + datetime.timedelta(days=200),
        )
        # Miembro cuyo mandato ya finalizó
        MembresiaComision.objects.create(
            usuario=self.user_ex,
            comision=MembresiaComision.Comision.DIRECTIVA,
            cargo=MembresiaComision.Cargo.VOCAL_TITULAR_1,
            fecha_desde=self.hoy - datetime.timedelta(days=400),
            fecha_hasta=self.hoy - datetime.timedelta(days=10),
        )

        # Miembro vigente revisora de cuentas
        self.user_rev = user_model.objects.create_user(
            username="revisor_user",
            first_name="Martín",
            last_name="Revisor",
            password="pass",
            must_change_password=False,
        )
        MembresiaComision.objects.create(
            usuario=self.user_rev,
            comision=MembresiaComision.Comision.REVISORA_CUENTAS,
            cargo=MembresiaComision.Cargo.REVISOR_TITULAR_1,
            fecha_desde=self.hoy - datetime.timedelta(days=50),
            fecha_hasta=self.hoy + datetime.timedelta(days=365),
        )

    def test_autoridades_page_status_and_template(self):
        response = self.client.get(reverse("accounts:autoridades"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "accounts/autoridades.html")

    def test_only_vigentes_directiva_and_revisora_are_displayed(self):
        response = self.client.get(reverse("accounts:autoridades"))
        content = response.content.decode()

        self.assertIn("Carlos Gómez", content)
        self.assertIn("Presidente/a", content)
        self.assertIn("Ana Martínez", content)
        self.assertIn("Secretario/a", content)
        self.assertIn("Martín Revisor", content)
        self.assertIn("Revisor/a de Cuentas Titular 1", content)
        # Mandato vencido no debe mostrarse
        self.assertNotIn("Pedro Antiguo", content)

    def test_navbar_contains_autoridades_link_in_institucional(self):
        response = self.client.get(reverse("home"))
        content = response.content.decode()
        self.assertIn(reverse("accounts:autoridades"), content)
        self.assertIn("Autoridades", content)


class CanonicalGroupsAndPermissionsTests(TestCase):
    def test_grupos_canonicos_existen_y_configuran_permisos(self):
        from django.apps import apps
        from django.contrib.auth.models import Group
        import importlib
        migration_0011 = importlib.import_module("apps.accounts.migrations.0011_setup_groups_and_permissions")
        # Ejecutamos la función de configuración de roles sobre los permisos ya poblados
        migration_0011.setup_roles_and_permissions(apps, None)

        grupo_admin = Group.objects.filter(name="Administradores").first()
        grupo_colab = Group.objects.filter(name="Colaboradores").first()
        grupo_mat = Group.objects.filter(name="Matriculados").first()

        self.assertIsNotNone(grupo_admin, "El grupo Administradores debe existir")
        self.assertIsNotNone(grupo_colab, "El grupo Colaboradores debe existir")
        self.assertIsNotNone(grupo_mat, "El grupo Matriculados debe existir")

        # Colaborador debe poder gestionar contenidos pero no usuarios ni matrículas
        colab_perm_codenames = set(grupo_colab.permissions.values_list("codename", flat=True))
        self.assertIn("add_contenido", colab_perm_codenames)
        self.assertIn("view_documento", colab_perm_codenames)
        self.assertNotIn("add_user", colab_perm_codenames)
        self.assertNotIn("add_matriculado", colab_perm_codenames)

        # Administrador debe poseer permisos de gestión integral
        admin_perm_codenames = set(grupo_admin.permissions.values_list("codename", flat=True))
        self.assertIn("add_user", admin_perm_codenames)
        self.assertIn("add_matriculado", admin_perm_codenames)
        self.assertIn("add_documento", admin_perm_codenames)
        self.assertIn("add_membresiacomision", admin_perm_codenames)

        # Matriculados no posee permisos de administración global
        self.assertEqual(grupo_mat.permissions.count(), 0)


class AuthenticationEdgeCasesTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.active_user = user_model.objects.create_user(
            username="usuario_activo",
            password="PasswordSegura123!",
            must_change_password=False,
        )
        self.inactive_user = user_model.objects.create_user(
            username="usuario_inactivo",
            password="PasswordSegura123!",
            is_active=False,
            must_change_password=False,
        )

    def test_usuario_inactivo_no_puede_iniciar_sesion(self):
        response = self.client.post(
            reverse("accounts:login"),
            {"username": "usuario_inactivo", "password": "PasswordSegura123!"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context["user"].is_authenticated)
        # Verifica mensaje de error de autenticación
        form = response.context["form"]
        self.assertTrue(form.errors)

    def test_login_con_espacios_en_blanco_al_inicio_o_final(self):
        # El formulario recorta o valida credenciales
        response = self.client.post(
            reverse("accounts:login"),
            {"username": " usuario_activo ", "password": "PasswordSegura123!"},
        )
        self.assertRedirects(response, reverse("home"))


class DynamicRoleDisplayAndDashboardNavTests(TestCase):
    def setUp(self):
        from django.contrib.auth.models import Group

        self.user_model = get_user_model()
        self.group_admin, _ = Group.objects.get_or_create(name="Administradores")
        self.group_colab, _ = Group.objects.get_or_create(name="Colaboradores")
        self.group_mat, _ = Group.objects.get_or_create(name="Matriculados")

        self.user_mat = self.user_model.objects.create_user(
            username="rol_matriculado",
            password="PasswordSegura123!",
            must_change_password=False,
        )
        self.user_mat.groups.add(self.group_mat)

        self.user_colab = self.user_model.objects.create_user(
            username="rol_colaborador",
            password="PasswordSegura123!",
            must_change_password=False,
        )
        self.user_colab.groups.add(self.group_colab)

        self.user_admin = self.user_model.objects.create_user(
            username="rol_administrador",
            password="PasswordSegura123!",
            must_change_password=False,
        )
        self.user_admin.groups.add(self.group_admin)

        self.user_super = self.user_model.objects.create_superuser(
            username="rol_super",
            email="super@example.com",
            password="PasswordSegura123!",
        )
        self.user_super.must_change_password = False
        self.user_super.save()

        self.user_sin_grupo = self.user_model.objects.create_user(
            username="rol_usuario",
            password="PasswordSegura123!",
            must_change_password=False,
        )

    def test_rol_display_dinamico_en_avatar_menu(self):
        casos = [
            (self.user_mat, "Matriculado"),
            (self.user_colab, "Colaborador"),
            (self.user_admin, "Administrador"),
            (self.user_super, "Administrador"),
            (self.user_sin_grupo, "Usuario"),
        ]
        for usuario, rol_esperado in casos:
            with self.subTest(username=usuario.username):
                self.assertEqual(usuario.rol_display, rol_esperado)
                self.client.force_login(usuario)
                response = self.client.get(reverse("accounts:dashboard"))
                self.assertEqual(response.status_code, 200)
                self.assertContains(
                    response,
                    f'<p class="text-[11px] text-tertiary-light mt-0.5">\n                                        {rol_esperado}\n                                    </p>',
                )

    def test_rol_display_prioridad_multiples_grupos(self):
        self.user_colab.groups.add(self.group_mat)
        self.assertEqual(self.user_colab.rol_display, "Colaborador")

        self.user_admin.groups.add(self.group_mat, self.group_colab)
        self.assertEqual(self.user_admin.rol_display, "Administrador")

    def test_dashboard_navbar_colaborador_muestra_contenidos_y_no_admin(self):
        self.client.force_login(self.user_colab)
        response = self.client.get(reverse("accounts:dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'data-tab-btn="perfil"')
        self.assertContains(response, 'data-tab-btn="contenidos"')
        self.assertNotContains(response, 'data-tab-btn="matricula"')
        self.assertNotContains(response, 'data-tab-btn="admin_usuarios"')
        self.assertNotContains(response, 'data-tab-btn="admin_comision"')
        self.assertNotContains(response, 'data-tab-btn="admin_matriculados"')
        self.assertNotContains(response, 'data-tab-btn="admin_documentos"')

    def test_dashboard_navbar_colaborador_matriculado_muestra_tres_pestanas(self):
        from apps.directory.models import Matriculado

        Matriculado.objects.create(
            usuario=self.user_colab,
            numero_matricula="9999",
        )
        self.user_colab.groups.add(self.group_mat)

        self.client.force_login(self.user_colab)
        response = self.client.get(reverse("accounts:dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.user_colab.rol_display, "Colaborador")
        self.assertContains(response, 'data-tab-btn="perfil"')
        self.assertContains(response, 'data-tab-btn="matricula"')
        self.assertContains(response, 'data-tab-btn="contenidos"')
        self.assertNotContains(response, 'data-tab-btn="admin_usuarios"')
        self.assertNotContains(response, 'data-tab-btn="admin_comision"')
        self.assertNotContains(response, 'data-tab-btn="admin_matriculados"')
        self.assertNotContains(response, 'data-tab-btn="admin_documentos"')




