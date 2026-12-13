# Communication Lab - SOLUTION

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
        self.buffer.append(f"SENT: {message}")
        return f"Message sent: {message}"
    
    def receive(self):
        if self.buffer:
            return self.buffer.pop(0).replace("SENT: ", "")
        return None


class VoiceChannel(CommunicationChannel):
    '''Voice-based communication channel'''
    def __init__(self):
        self.buffer = []
    
    def send(self, message):
        self.buffer.append(f"VOICE_SENT: {message}")
        return f"Voice message sent: {message}"
    
    def receive(self):
        if self.buffer:
            return self.buffer.pop(0).replace("VOICE_SENT: ", "")
        return None


class CommunicationManager:
    '''Manages multiple communication channels'''
    def __init__(self):
        self.channels = {}
    
    def add_channel(self, name, channel):
        self.channels[name] = channel
    
    def send_message(self, channel_name, message):
        if channel_name in self.channels:
            return self.channels[channel_name].send(message)
        return f"Channel {channel_name} not found"
    
    def receive_message(self, channel_name):
        if channel_name in self.channels:
            return self.channels[channel_name].receive()
        return None


def create_communication_manager():
    return CommunicationManager()
