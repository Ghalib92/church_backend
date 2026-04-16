from django.urls import path

from .views import DonationListView, DonationInitiateView, DonationVerifyView

urlpatterns = [
    path("initiate/", DonationInitiateView.as_view(), name="donation-initiate"),
    path("verify/", DonationVerifyView.as_view(), name="donation-verify"),
    path("", DonationListView.as_view(), name="donation-list"),
]
