# responcible for registering a new user 
# takes user details from api request and validates them, saves in the db

from rest_framework import serializers
from django.contrib.auth import get_user_model

# storing the user model in a var
User = get_user_model()


# a class to tell django this is a serializer model
class UserRegistrationSerializer(serializers.ModelSerializer):

    # password must not be visible or fetched when asked user data and min 8 char
    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    # this class tells what details should be considered
    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'phone_number',
            'password'
        ]

    # after validation it creates var for all values from dict type and returnes
    def create(self, validated_data):
        return User.objects.create_user(**validated_data)



# login seriazer class

# take data from web and send python obj to django
from rest_framework import serializers
from django.contrib.auth import authenticate
from django.contrib.auth import get_user_model

# take the current user data iir obj
User = get_user_model()


class LoginSerializer(serializers.Serializer):

    # field for mail, pass
    email = serializers.EmailField()
    password = serializers.CharField(
        write_only=True
    )

    # function to cross check
    def validate(self, data):

        email = data.get("email")
        password = data.get("password")

        user = authenticate(
            request=self.context.get("request"),
            username=email,
            password=password
        )

        if not user:
            raise serializers.ValidationError(
                "Invalid email or password."
            )

        if not user.is_active:
            raise serializers.ValidationError(
                "This account is inactive."
            )

        data["user"] = user

        #on success adds object parameter to mail and pass
        return data


# to show profile
from rest_framework import serializers
from .models import User


class ProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ["id", "username", "email"]
        read_only_fields = ["id", "email"]


from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers


# to change pass
class ChangePasswordSerializer(serializers.Serializer):

    old_password = serializers.CharField()
    new_password = serializers.CharField()
    confirm_new_password = serializers.CharField()

    def validate(self, attrs):
        user = self.context["request"].user

        if not user.check_password(attrs["old_password"]):
            raise serializers.ValidationError({
                "old_password": "Current password is incorrect."
            })

        if attrs["new_password"] != attrs["confirm_new_password"]:
            raise serializers.ValidationError({
                "confirm_new_password": "Passwords do not match."
            })

        validate_password(attrs["new_password"], user)

        return attrs

    def save(self):
        user = self.context["request"].user
        user.set_password(self.validated_data["new_password"])
        user.save()

        return user