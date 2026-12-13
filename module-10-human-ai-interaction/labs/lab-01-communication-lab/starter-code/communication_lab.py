# Human-AI Communication Lab
#
# Implement the communication channels and manager. The tests in ../tests
# define the expected send/receive behavior.

class CommunicationChannel:
    '''Base class for communication channels'''
    def send(self, message):
        raise NotImplementedError("Subclasses must implement send()")

    def receive(self):
        raise NotImplementedError("Subclasses must implement receive()")


class TextChannel(CommunicationChannel):
    '''Text-based communication channel'''
    def __init__(self):
        self.buffer = []

    def send(self, message):
        # TODO: store the message and return "Message sent: <message>"
        raise NotImplementedError("Implement TextChannel.send")

    def receive(self):
        # TODO: return the oldest buffered message, or None when empty
        raise NotImplementedError("Implement TextChannel.receive")


class VoiceChannel(CommunicationChannel):
    '''Voice-based communication channel'''
    def __init__(self):
        self.buffer = []

    def send(self, message):
        # TODO: store the message and return "Voice message sent: <message>"
        raise NotImplementedError("Implement VoiceChannel.send")

    def receive(self):
        # TODO: return the oldest buffered message, or None when empty
        raise NotImplementedError("Implement VoiceChannel.receive")


class CommunicationManager:
    '''Manages multiple communication channels'''
    def __init__(self):
        self.channels = {}

    def add_channel(self, name, channel):
        self.channels[name] = channel

    def send_message(self, channel_name, message):
        # TODO: delegate to the named channel, or return
        # "Channel <name> not found"
        raise NotImplementedError("Implement CommunicationManager.send_message")

    def receive_message(self, channel_name):
        # TODO: delegate to the named channel, or return None
        raise NotImplementedError("Implement CommunicationManager.receive_message")


def create_communication_manager():
    return CommunicationManager()
