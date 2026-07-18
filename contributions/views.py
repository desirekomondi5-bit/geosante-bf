from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from core.permissions import EstAuthentifie, EstValidateurOuAdmin
from .models import Contribution
from .serializers import ContributionSerializer


class ContributionViewSet(viewsets.ModelViewSet):
    serializer_class = ContributionSerializer
    permission_classes = [EstAuthentifie]

    def get_queryset(self):
        queryset = Contribution.objects.all()
        statut = self.request.query_params.get('statut')
        mes_contributions = self.request.query_params.get('mes_contributions')

        if statut:
            queryset = queryset.filter(statut=statut)
        if mes_contributions == 'true':
            queryset = queryset.filter(auteur=self.request.user)

        return queryset

    def perform_create(self, serializer):
        serializer.save(auteur=self.request.user)

    @action(detail=True, methods=['post'], permission_classes=[EstValidateurOuAdmin])
    def valider(self, request, pk=None):
        contribution = self.get_object()
        contribution.valider(validateur=request.user)
        return Response({'statut': contribution.statut})

    @action(detail=True, methods=['post'], permission_classes=[EstValidateurOuAdmin])
    def rejeter(self, request, pk=None):
        contribution = self.get_object()
        commentaire = request.data.get('commentaire', '')
        contribution.rejeter(validateur=request.user, commentaire=commentaire)
        return Response({'statut': contribution.statut})