from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect
from django.views import View

from .models import Conversation, Message
from .services import gemini_chat_completion

SYSTEM_PROMPT = "You are a helpful assistant."

class ChatView(LoginRequiredMixin, View):
    template_name = "gemini_chat/chat.html"

    def _get_conversation(self, request):
        conv, created = Conversation.objects.get_or_create(user=request.user)
        if created:
            Message.objects.create(conversation=conv, role="system", content=SYSTEM_PROMPT)
        return conv

    def get(self, request):
        conv = self._get_conversation(request)
        return render(request, self.template_name, {"messages": conv.messages.all()})

    def post(self, request):
        conv = self._get_conversation(request)

        if "clear" in request.POST:
            conv.messages.all().delete()
            Message.objects.create(conversation=conv, role="system", content=SYSTEM_PROMPT)
            return redirect("gemini_chat:chat")

        text = (request.POST.get("message") or "").strip()
        if not text:
            return redirect("gemini_chat:chat")

        Message.objects.create(conversation=conv, role="user", content=text)

        messages = [{"role": m.role, "content": m.content} for m in conv.messages.all()]

        try:
            answer = gemini_chat_completion(messages)
        except Exception as e:
            answer = f"Error: {e}"

        Message.objects.create(conversation=conv, role="assistant", content=answer)
        return redirect("gemini_chat:chat")
