from django.urls import path, include
from users.views.authentication_views import (
    UserRegistrationView,
    CustomLoginView,
    EmailVerificationSendView,
    EmailVerificationConfirmView,
    EmailVerificationLinkView,
    EmailChangeRequestView,
    EmailChangeConfirmView,
    UserLogoutView
)
from users.views.profile_views import (
    MeView,
    UpdateProfileView,
    UpdateNiveauView,
    UpdatePaysView,
    UpdatePaysNiveauView,
    MeGamificationView,
    UpdateUserXPView,
    LeaderboardView,
    MyChildrenView,
    ChildOverviewView,
    AddChildView,
    RemoveChildView,
    CreateChildAccountView,
    ParentInvitationsListView,
    ParentInvitationRespondView,
    MyOverviewView,
    RecommendationsView,
    DailyLoginStreakView,
    ChangePasswordView,
    UserListView,
    CheckEmailExistsView,
)
from users.views.progression_views import MyProgressionView, ChildProgressionView, MyQuizResultView
from users.views.professeur_views import (
    ProfElevesView,
    ProfChapitreView,
    ProfExerciceView, ProfStatutExerciceView,
    ProfAccesView,
    ProfAccesDetailView,
)
from users.views.devoirs_views import MesDevoirsView, ProfDevoirsView, ProfDevoirDetailView
from users.views.social_auth_views import GoogleLoginView, GoogleOAuthCodeExchangeView, GoogleOAuthAccessTokenView
from rest_framework.routers import DefaultRouter
from users.views.notifications_views import UserNotificationViewSet
from users.views.preferences_views import (
    UserFavoriteMatiereListCreateView,
    UserFavoriteMatiereDetailView,
    UserSelectedMatiereListCreateView,
    UserSelectedMatiereDetailView,
    get_user_preferences,
    bulk_update_preferences,
    add_favorite_matiere,
    remove_favorite_matiere,
    add_selected_matiere,
    remove_selected_matiere,
    set_active_matiere
)
from rest_framework_simplejwt.views import TokenRefreshView
from django_rest_passwordreset.views import reset_password_request_token, reset_password_confirm

router = DefaultRouter()
router.register(r'notifications', UserNotificationViewSet, basename='user-notification')

urlpatterns = [
    
    # API REST Endpoints existants
    path('register/', UserRegistrationView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),  #  login personnalisé
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),  # renouveler le token
    path('password/reset/', reset_password_request_token, name='password_reset'), #reset password
    path('password/reset/confirm/', reset_password_confirm, name='password_reset_confirm'),
    path('email/send-code/', EmailVerificationSendView.as_view(), name='email_send_code'),
    path('email/verify-code/', EmailVerificationConfirmView.as_view(), name='email_verify_code'),
    path('email/verify-link/<str:token>/', EmailVerificationLinkView.as_view(), name='email_verify_link'),
    path('email/change/', EmailChangeRequestView.as_view(), name='email_change'),
    path('email/change-confirm/<str:token>/', EmailChangeConfirmView.as_view(), name='email_change_confirm'),
    path('logout/', UserLogoutView.as_view(), name='logout'),
    path('users/', UserListView.as_view(), name='user_list'),  # Liste des utilisateurs
    path('me/', MeView.as_view(), name='me'),  # pour obtenir les infos de l'utilisateur connecté
    path('me/gamification/', MeGamificationView.as_view(), name='me_gamification'),
    path('me/update-xp/', UpdateUserXPView.as_view(), name='me_update_xp'),
    path('me/daily-login/', DailyLoginStreakView.as_view(), name='me_daily_login'),
    path('me/overview/', MyOverviewView.as_view(), name='me_overview'),
    path('me/recommendations/', RecommendationsView.as_view(), name='me_recommendations'),
    path('me/progression/', MyProgressionView.as_view(), name='me_progression'),
    path('me/quiz-resultats/', MyQuizResultView.as_view(), name='me_quiz_resultats'),
    # Notifications
    path('', include(router.urls)),
    path('leaderboard/', LeaderboardView.as_view(), name='leaderboard'),
    path('me/children/', MyChildrenView.as_view(), name='me_children'),
    path('me/children/add/', AddChildView.as_view(), name='add_child'),
    path('me/parent-invitations/', ParentInvitationsListView.as_view(), name='parent_invitations'),
    path('me/parent-invitations/<int:invitation_id>/respond/', ParentInvitationRespondView.as_view(), name='parent_invitation_respond'),
    path('me/children/create/', CreateChildAccountView.as_view(), name='create_child_account'),
    path('me/children/<int:child_id>/remove/', RemoveChildView.as_view(), name='remove_child'),
    path('check-email-exists/', CheckEmailExistsView.as_view(), name='check_email_exists'),
    path('children/<int:child_id>/overview/', ChildOverviewView.as_view(), name='child_overview'),
    path('children/<int:child_id>/progression/', ChildProgressionView.as_view(), name='child_progression'),
    # Espace professeur
    path('prof/eleves/', ProfElevesView.as_view(), name='prof_eleves'),
    path('prof/eleves/<int:child_id>/chapitres/<int:notion_id>/', ProfChapitreView.as_view(), name='prof_chapitre'),
    path('prof/eleves/<int:child_id>/exercices/<int:exercice_id>/statut/', ProfStatutExerciceView.as_view(), name='prof_statut_exercice'),
    path('prof/exercices/<int:exercice_id>/', ProfExerciceView.as_view(), name='prof_exercice'),
    path('prof/eleves/<int:child_id>/devoirs/', ProfDevoirsView.as_view(), name='prof_devoirs'),
    path('prof/eleves/<int:child_id>/devoirs/<int:exercice_id>/', ProfDevoirDetailView.as_view(), name='prof_devoir_detail'),
    path('me/devoirs/', MesDevoirsView.as_view(), name='me_devoirs'),
    path('prof/acces/', ProfAccesView.as_view(), name='prof_acces'),
    path('prof/acces/<int:user_id>/', ProfAccesDetailView.as_view(), name='prof_acces_detail'),
    path('me/update/', UpdateProfileView.as_view(), name='me_update'),  # pour modifier les coordonnées utilisateur
    path('me/change-password/', ChangePasswordView.as_view(), name='me_change_password'),
    path('me/niveau/', UpdateNiveauView.as_view(), name='me_niveau'),  # pour modifier le niveau utilisateur
    path('me/pays/', UpdatePaysView.as_view(), name='me_pays'),  # pour modifier le pays utilisateur
    path('me/pays-niveau/', UpdatePaysNiveauView.as_view(), name='me_pays_niveau'),  # pour modifier pays et niveau ensemble
    
    # URLs pour les préférences utilisateur
    path('preferences/', get_user_preferences, name='user_preferences'),
    path('preferences/bulk-update/', bulk_update_preferences, name='bulk_update_preferences'),
    
    # URLs pour les matières favorites
    path('favorites/', UserFavoriteMatiereListCreateView.as_view(), name='favorite_matieres'),
    path('favorites/<int:pk>/', UserFavoriteMatiereDetailView.as_view(), name='favorite_matiere_detail'),
    path('favorites/add/<int:matiere_id>/', add_favorite_matiere, name='add_favorite_matiere'),
    path('favorites/remove/<int:matiere_id>/', remove_favorite_matiere, name='remove_favorite_matiere'),
    
    # URLs pour les onglets sélectionnés
    path('selected/', UserSelectedMatiereListCreateView.as_view(), name='selected_matieres'),
    path('selected/<int:pk>/', UserSelectedMatiereDetailView.as_view(), name='selected_matiere_detail'),
    path('selected/add/<int:matiere_id>/', add_selected_matiere, name='add_selected_matiere'),
    path('selected/remove/<int:matiere_id>/', remove_selected_matiere, name='remove_selected_matiere'),
    path('selected/set-active/<int:matiere_id>/', set_active_matiere, name='set_active_matiere'),

    # Routes pour l'authentification Google
    path('auth/google/', GoogleLoginView.as_view(), name='google_login'),  # One Tap / id_token
    path('auth/google/oauth-exchange/', GoogleOAuthCodeExchangeView.as_view(), name='google_oauth_exchange'),  # OAuth code -> JWT
    path('auth/google/oauth-token/', GoogleOAuthAccessTokenView.as_view(), name='google_oauth_token'),  # OAuth access_token -> JWT
]
