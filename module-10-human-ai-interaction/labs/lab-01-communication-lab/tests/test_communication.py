# Tests for Human-AI Communication

import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "starter-code")))

from communication_lab import (
    CommunicationChannel,
    TextChannel,
    VoiceChannel,
    CommunicationManager,
    create_communication_manager,
)


class TestCommunicationChannel:
    def test_base_channel_is_abstract(self):
        with pytest.raises(NotImplementedError):
            CommunicationChannel().send("hello")

    def test_base_receive_is_abstract(self):
        with pytest.raises(NotImplementedError):
            CommunicationChannel().receive()


class TestTextChannel:
    def test_send(self):
        channel = TextChannel()
        assert "Hello AI" in channel.send("Hello AI")

    def test_receive_after_send(self):
        channel = TextChannel()
        channel.send("Hello AI")
        assert channel.receive() == "Hello AI"

    def test_receive_empty(self):
        assert TextChannel().receive() is None


class TestVoiceChannel:
    def test_send_and_receive(self):
        channel = VoiceChannel()
        channel.send("Voice hello")
        assert channel.receive() == "Voice hello"


class TestCommunicationManager:
    def test_add_and_use_channel(self):
        manager = create_communication_manager()
        manager.add_channel("text", TextChannel())
        result = manager.send_message("text", "Test message")
        assert "Test message" in result
        assert manager.receive_message("text") == "Test message"

    def test_missing_channel(self):
        manager = CommunicationManager()
        assert "not found" in manager.send_message("missing", "message")
        assert manager.receive_message("missing") is None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
