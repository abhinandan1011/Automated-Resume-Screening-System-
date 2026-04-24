from rest_framework import serializers

class ResumeUploadSerializer(serializers.Serializer):
    job_description = serializers.CharField()
    resumes = serializers.ListField(
        child=serializers.FileField()
    )
