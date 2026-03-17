from rest_framework import serializers
from .models import Todo, GroupTask


class TodoSerializer(serializers.ModelSerializer):
    # user = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        fields = [
            "id",
            "title",
            "description",
            "group",
            "status",
            "slug",
            # "user",
            "start_date",
            "end_date",
        ]
        model = Todo

    def create(self, validated_data):
        request = self.context.get("request")
        validated_data["user"] = request.user
        return super().create(validated_data)
