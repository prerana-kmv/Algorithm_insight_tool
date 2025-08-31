import requests
import json
from datetime import datetime

class OllamaClient:
    def __init__(self, base_url="http://localhost:11434"):
        self.base_url = base_url
        self.default_model = "llama3"
        self.fallback_model = "llama3.2:1b"
        # Model-specific parameters
        self.model_params = {
            "llama3": {
                "temperature": 0.7,        # Balance between creativity and consistency
                "top_p": 0.9,             # Nucleus sampling for focused outputs
                "top_k": 40,              # Limit vocabulary for precise responses
                "num_ctx": 4096,          # Large context window
                "num_predict": 1000,      # Longer, detailed responses
                "repeat_penalty": 1.1,    # Reduce repetition
                "repeat_last_n": 64,      # Look back for repetitions
                "seed": 42,              # Consistent results
                "stop": ["</analysis>", "</insight>", "Human:", "Assistant:"],
                "mirostat_mode": 2,      # Dynamic temperature adjustment
                "mirostat_tau": 5.0,     # Target surprise value
                "mirostat_eta": 0.1      # Learning rate
            },
            "llama3.2:1b": {
                "temperature": 0.8,       # Slightly more creative for smaller model
                "top_p": 0.95,
                "top_k": 30,
                "num_ctx": 2048,         # Smaller context window
                "num_predict": 500,      # Shorter responses
                "repeat_penalty": 1.05,
                "seed": 42
            }
        }

    def test_connection(self):
        """Test connection to Ollama server"""
        try:
            response = requests.get(f"{self.base_url}/api/version")
            if response.status_code == 200:
                return True
            return False
        except Exception as e:
            raise Exception(f"Failed to connect to Ollama server: {str(e)}")
        
        # Model-specific parameters
        self.model_params = {
            "llama3": {
                "temperature": 0.7,        # Balance between creativity and consistency
                "top_p": 0.9,             # Nucleus sampling for focused outputs
                "top_k": 40,              # Limit vocabulary for precise responses
                "num_ctx": 4096,          # Large context window
                "num_predict": 1000,      # Longer, detailed responses
                "repeat_penalty": 1.1,    # Reduce repetition
                "repeat_last_n": 64,      # Look back for repetitions
                "seed": 42,              # Consistent results
                "stop": ["</analysis>", "</insight>", "Human:", "Assistant:"],
                "mirostat_mode": 2,      # Dynamic temperature adjustment
                "mirostat_tau": 5.0,     # Target surprise value
                "mirostat_eta": 0.1      # Learning rate
            },
            "llama3.2:1b": {
                "temperature": 0.8,       # Slightly more creative for smaller model
                "top_p": 0.95,
                "top_k": 30,
                "num_ctx": 2048,         # Smaller context window
                "num_predict": 500,      # Shorter responses
                "repeat_penalty": 1.05,
                "seed": 42
            }
        }
        
    def analyze_data(self, prompt, model=None, timeout=45):
        """Send data to Ollama for analysis with enhanced parameters and fallback. Timeout in seconds."""
        if model is None:
            model = "llama3.3:1b"  # Default to the new faster model
        try:
            # First try with the specified or default model
            response = self._make_request(prompt, model, timeout=timeout)
            # If the main model fails, try fallback
            if not response and model != self.fallback_model:
                print(f"Warning: {model} failed, falling back to {self.fallback_model}")
                response = self._make_request(prompt, self.fallback_model, timeout=timeout)
            return response
        except requests.exceptions.Timeout:
            return self._format_error_response("AI analysis timed out. Please try a smaller model or try again later.")
        except Exception as e:
            print(f"Error in analyze_data: {str(e)}")
            return self._format_error_response(str(e))
            
    def _make_request(self, prompt, model, timeout=45):
        """Make the actual API request with model-specific parameters and timeout"""
        try:
            model_options = self.model_params.get(model, self.model_params[self.default_model])
            response = requests.post(
                f"{self.base_url}/api/generate",
                json={
                    "model": model,
                    "prompt": prompt,
                    "stream": False,
                    "options": model_options
                },
                headers={"Content-Type": "application/json"},
                timeout=timeout
            )
            if response.status_code == 200:
                return self._parse_response(response.json())
            else:
                return {
                    "error": f"Error from Ollama API: {response.status_code}",
                    "details": response.text
                }
        except requests.exceptions.Timeout:
            raise
        except requests.exceptions.RequestException as e:
            return {
                "error": "Failed to connect to Ollama",
                "details": str(e)
            }
    
    def _parse_response(self, response_data):
        """Parse and structure Ollama's response with enhanced error handling"""
        try:
            insights = response_data.get('response', '')
            if not insights:
                return self._format_error_response("Empty response from model")
            
            # Split insights into sections with better structure
            sections = {
                'posting_times': [],
                'content_strategy': [],
                'engagement_patterns': [],
                'recommendations': [],
                'improvements': [],
                'metadata': {
                    'model_used': response_data.get('model', 'unknown'),
                    'total_tokens': response_data.get('total_tokens', 0),
                    'processing_time': response_data.get('processing_time', 0)
                }
            }
            
            # Enhanced section detection
            section_keywords = {
                'posting_times': ['posting time', 'optimal time', 'best time', 'schedule'],
                'content_strategy': ['content', 'post type', 'strategy', 'format'],
                'engagement_patterns': ['engagement', 'interaction', 'response', 'pattern'],
                'recommendations': ['recommend', 'suggest', 'should', 'could'],
                'improvements': ['improve', 'enhance', 'optimize', 'better']
            }
            
            current_section = None
            buffer = []
            
            for line in insights.split('\n'):
                line = line.strip()
                if not line:
                    continue
                
                # Detect section based on keywords
                for section, keywords in section_keywords.items():
                    if any(keyword in line.lower() for keyword in keywords):
                        if buffer and current_section:
                            sections[current_section].extend(buffer)
                        current_section = section
                        buffer = []
                        break
                
                # Add line to current section
                if current_section and (line.startswith('-') or line.startswith('•')):
                    cleaned_line = line.lstrip('-•').strip()
                    if cleaned_line:
                        buffer.append(cleaned_line)
            
            # Add remaining buffer
            if buffer and current_section:
                sections[current_section].extend(buffer)
            
            # Validate sections
            for section, items in sections.items():
                if section != 'metadata' and not items:
                    sections[section] = ['No specific insights available for ' + section.replace('_', ' ')]
            
            return {
                'success': True,
                'sections': sections,
                'raw_response': insights
            }
            
        except Exception as e:
            return self._format_error_response(f"Failed to parse response: {str(e)}")
    
    def _format_error_response(self, error_message):
        """Format error responses consistently"""
        return {
            'success': False,
            'error': error_message,
            'sections': {
                'posting_times': ['Unable to analyze posting times due to error'],
                'content_strategy': ['Unable to analyze content strategy due to error'],
                'engagement_patterns': ['Unable to analyze engagement patterns due to error'],
                'recommendations': ['System encountered an error. Please try again'],
                'improvements': ['System encountered an error. Please try again'],
                'metadata': {
                    'error': error_message,
                    'timestamp': datetime.now().isoformat()
                }
            }
        }
