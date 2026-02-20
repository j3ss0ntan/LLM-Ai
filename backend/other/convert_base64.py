import base64
import json

class Base64Converter:
    @staticmethod
    def encode_to_base64(data) -> str:        
        """Encode data to base64 string"""
        if isinstance(data, str):
            input_string = data
        else:
            input_string = json.dumps(data)
        encoded_bytes = base64.b64encode(input_string.encode('utf-8'))        
        return encoded_bytes.decode('utf-8')
    
    @staticmethod
    def decode_from_base64(data: str) -> str:        
        """Decode base64 string to original data"""
        try:
            # Remove 'data:' prefix if present
            if data.startswith('data:'):
                data = data[5:]
            decoded_bytes = base64.b64decode(data)
            return decoded_bytes.decode('utf-8')
        except Exception as e:
            raise ValueError(f"Failed to decode base64: {str(e)}")