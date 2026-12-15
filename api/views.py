from rest_framework import status
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .ml import append_training_row, predict_category


class PredictCategory(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        description = request.data.get('description')
        try:
            predicted_category = predict_category(description)
        except ValueError as exc:
            message = str(exc)
            if 'description' in message.lower():
                return Response({'detail': message}, status=status.HTTP_400_BAD_REQUEST)
            return Response(
                {'detail': 'Category prediction is temporarily unavailable.'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )
        except OSError:
            return Response(
                {'detail': 'Category prediction is temporarily unavailable.'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )
        return Response({'predicted_category': predicted_category}, status=status.HTTP_200_OK)


class UpdateDataset(APIView):
    # Dataset changes are administrative maintenance, never a public user action.
    permission_classes = [IsAdminUser]

    def post(self, request):
        new_data = request.data.get('new_data')
        if not isinstance(new_data, dict):
            return Response({'detail': 'new_data must be an object.'}, status=status.HTTP_400_BAD_REQUEST)

        description = new_data.get('description')
        category = new_data.get('category')
        try:
            append_training_row(description, category)
        except ValueError as exc:
            message = str(exc)
            if message == 'Dataset schema is invalid.':
                return Response({'detail': message}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
            return Response({'detail': message}, status=status.HTTP_400_BAD_REQUEST)
        except OSError:
            return Response(
                {'detail': 'Dataset could not be updated.'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        return Response({'detail': 'Dataset updated.'}, status=status.HTTP_200_OK)
