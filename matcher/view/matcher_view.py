import os
from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from face_matcher import settings
from matcher.models import Person
from matcher.serializers import PersonSerializer
from service.utils import compare_faces


class PersonCreateAPIView(APIView):
    def post(self, request):
        serializer = PersonSerializer(data=request.data)
        if not serializer.is_valid():
            return render(request, 'add_success.html')
        data2 = serializer.save()
        data = serializer.validated_data
        context = {
            "add_info": data2,
                }
        return render(request, 'add_success.html', context)

        # return Response({"message": "Person create successfully"}, status=status.HTTP_201_CREATED)


class GetInfoView(APIView):
    def __init__(self):
        super(GetInfoView, self).__init__()

    def get(self, request):
        serializer = PersonSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({f"message: Serializer data validation failed, errors: {serializer.errors}"}, status.HTTP_400_BAD_REQUEST)
        query_set = Person.objects.all()
        if not query_set:
            return Response({f"message: Person info not found."}, status.HTTP_404_NOT_FOUND)
        return Response({f"message: Person info found. data: {query_set}"}, status.HTTP_200_OK)


class MatchingView(APIView):
    def __init__(self):
        super(MatchingView, self).__init__()

    def post(self, request):
        try:
            uploaded_file = request.FILES.get('photo')
            if not uploaded_file:
                return Response({"error": "No image provided"}, status=status.HTTP_400_BAD_REQUEST)

            matches = []
            for person in Person.objects.all():
                stored_path = os.path.join(settings.MEDIA_ROOT, person.photo.name)
                is_match, confidence = compare_faces(uploaded_file, stored_path)
                if is_match:
                    matches.append({
                        "name": person.name,
                        "age": person.age,
                        "gender": person.get_gender_display(),
                        "eye_color": person.eye_color,
                        "photo": request.build_absolute_uri(person.photo.url),
                        "address": person.address,
                        "confidence": confidence
                    })

            if matches:
                best_match = max(matches, key=lambda x: x['confidence'])
                # return Response(f"message: matched: {best_match.get("confidence")}%", status=status.HTTP_200_OK)
                context = {
                    "matched_person": best_match  # Best match, for example
                }
                return render(request, 'result.html', context)

            return render(request, 'result.html')

        except Exception as e:
            return Response({f"message: Unexpected error for while matching face"}, status.HTTP_400_BAD_REQUEST)