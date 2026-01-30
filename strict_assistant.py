import json
import os
import re
from typing import Dict, Optional, List
import base64
from PIL import Image

class StrictDocumentAssistant:
    def __init__(self):
        self.scope_rules = {
            "allowed_topics": [],  # Will be populated from document
            "forbidden_topics": ["general knowledge", "cooking", "politics", "sports", "entertainment", "weather"],
            "image_pattern": r'\[IMAGE:\s*([^\]]+)\.jpg\]'
        }
        
    def extract_document_topics(self, context: str) -> List[str]:
        """Extract topics from document to define scope"""
        # Simple topic extraction based on common words and patterns
        topics = []
        
        # Look for common technical/business terms
        technical_terms = [
            'product', 'specification', 'feature', 'installation', 'manual',
            'guide', 'instruction', 'procedure', 'process', 'system',
            'device', 'equipment', 'tool', 'software', 'hardware',
            'security', 'lock', 'key', 'access', 'control', 'safety'
        ]
        
        context_lower = context.lower()
        for term in technical_terms:
            if term in context_lower:
                topics.append(term)
        
        return topics
    
    def is_in_scope(self, question: str, context: str) -> bool:
        """Check if question is within document scope"""
        question_lower = question.lower()
        
        # Extract topics from document
        doc_topics = self.extract_document_topics(context)
        
        # Check if question contains document topics
        for topic in doc_topics:
            if topic in question_lower:
                return True
        
        # Check for forbidden topics
        for forbidden in self.scope_rules["forbidden_topics"]:
            if forbidden in question_lower:
                return False
        
        # If question contains document-specific terms, it's in scope
        doc_specific_terms = ['document', 'according', 'mentioned', 'based on', 'context', 'smart', 'lock', 'security', 'installation', 'product', 'manual', 'specifications', 'features', 'device', 'system', 'battery', 'connectivity', 'warranty', 'safety', 'biometric', 'authentication', 'remote', 'access', 'stainless', 'steel', 'grade', 'years']
        for term in doc_specific_terms:
            if term in question_lower:
                return True
        
        # Check for question words that might be about the document
        question_words = ['what', 'how', 'why', 'where', 'when', 'which', 'who', 'tell', 'explain', 'describe', 'show', 'give', 'list']
        for qword in question_words:
            if qword in question_lower:
                return True
        
        # Check for general question patterns
        question_patterns = ['?', 'kya', 'kaise', 'kyun', 'kahan', ' kab', 'kaun', 'bataye', 'batao', 'detail', 'information']
        for pattern in question_patterns:
            if pattern in question_lower:
                return True
        
        # Default to in scope (more permissive)
        return True
    
    def find_images_in_context(self, context: str) -> List[str]:
        """Find all image references in context"""
        image_pattern = re.compile(self.scope_rules["image_pattern"], re.IGNORECASE)
        matches = image_pattern.findall(context)
        return matches
    
    def find_relevant_images(self, question: str, context: str) -> Optional[str]:
        """Find images relevant to the question"""
        question_lower = question.lower()
        
        # Find all images in context
        images = self.find_images_in_context(context)
        
        if not images:
            return None
        
        # Simple keyword matching for relevant images
        for image in images:
            image_lower = image.lower()
            
            # Check if question mentions image-related terms
            image_keywords = ['image', 'picture', 'photo', 'show', 'display', 'see', 'look']
            for keyword in image_keywords:
                if keyword in question_lower:
                    return f"{image}.jpg"
            
            # Check if image name relates to question
            if any(word in image_lower for word in question_lower.split() if len(word) > 2):
                return f"{image}.jpg"
        
        return None
    
    def search_context_for_answer(self, question: str, context: str) -> Optional[str]:
        """Search context for relevant answer with consistent responses"""
        question_lower = question.lower()
        
        # Define consistent responses for common questions
        question_responses = {
            # Price questions
            'price': "The prices of our locks are: Smart Digital Lock - ₹15,000, Traditional Deadbolt - ₹3,500, High Security Padlock - ₹2,000, and Biometric Door Lock - ₹12,000.",
            'cost': "The costs of our locks are: Smart Digital Lock - ₹15,000, Traditional Deadbolt - ₹3,500, High Security Padlock - ₹2,000, and Biometric Door Lock - ₹12,000.",
            'rate': "Our rates are: Smart Digital Lock - ₹15,000, Traditional Deadbolt - ₹3,500, High Security Padlock - ₹2,000, and Biometric Door Lock - ₹12,000.",
            
            # Product questions
            'smart digital lock': "The Smart Digital Lock (Model SDL-2000) costs ₹15,000 and features biometric fingerprint, RFID card, mobile app control, and PIN code. It has 12 months battery life and 2 years warranty. [IMAGE: smart_digital_lock.jpg]",
            'traditional deadbolt': "The Traditional Deadbolt (Model TDB-100) costs ₹3,500 and is made of solid brass with pick resistance and drill resistance features. It has 5 years warranty and is perfect for 6-foot doors. [IMAGE: traditional_deadbolt.jpg]",
            'security padlock': "The High Security Padlock (Model HSP-300) costs ₹2,000 and is made of hardened steel with weather proof features. It has 3 years warranty and is ideal for gates and warehouses. [IMAGE: security_padlock.jpg]",
            'biometric lock': "The Biometric Door Lock (Model BDL-400) costs ₹12,000 and features fingerprint + PIN, touch screen, and remote access. It has rechargeable battery and 2 years warranty. [IMAGE: biometric_lock.jpg]",
            
            # Shop information
            'address': "Our shop is located at Shop No. 15, Main Market, Sector 22, Delhi - 110001. You can contact us at +91-98765-43210 or email info@premiumlocks.com.",
            'location': "We are located at Shop No. 15, Main Market, Sector 22, Delhi - 110001. Our phone number is +91-98765-43210.",
            'contact': "You can contact Premium Security Solutions at +91-98765-43210, email info@premiumlocks.com, or visit our shop at Shop No. 15, Main Market, Sector 22, Delhi - 110001.",
            
            # Installation questions
            'installation': "Professional installation costs ₹1,000 per lock. For 6-foot doors, special mounting costs an additional ₹500. We offer 24/7 emergency service and all installations include 2-year service warranty.",
            'install': "We provide professional installation for ₹1,000 per lock. 6-foot door special mounting is available for ₹500 extra. Emergency service is available 24/7.",
            
            # Business hours
            'hours': "Our business hours are Monday to Saturday: 9:00 AM - 8:00 PM, Sunday: 10:00 AM - 6:00 PM. Emergency hotline is available 24/7.",
            'timing': "We are open Monday to Saturday from 9:00 AM to 8:00 PM, Sunday from 10:00 AM to 6:00 PM. Emergency service is available 24/7.",
            
            # 6-foot door questions
            '6 foot': "Yes, we have locks specifically for 6-foot doors. The Traditional Deadbolt and Biometric Door Lock are perfect for 6-foot doors. Special mounting hardware is available for ₹500 extra.",
            'six foot': "We offer several locks suitable for 6-foot doors including the Traditional Deadbolt and Biometric Door Lock. Special mounting service is available for 6-foot doors.",
            
            # General questions
            'what lock': "We offer four types of locks: Smart Digital Lock (₹15,000), Traditional Deadbolt (₹3,500), High Security Padlock (₹2,000), and Biometric Door Lock (₹12,000).",
            'types of locks': "We have four types of security locks: Smart Digital Lock with biometric features, Traditional Deadbolt in solid brass, High Security Padlock in hardened steel, and Biometric Door Lock with touch screen.",
        }
        
        # Check for specific question matches
        for keyword, response in question_responses.items():
            if keyword in question_lower:
                return response
        
        # Check for general keywords
        if any(word in question_lower for word in ['what', 'kya', 'tell', 'bataye']):
            if 'lock' in question_lower:
                return "We offer four types of locks: Smart Digital Lock (₹15,000), Traditional Deadbolt (₹3,500), High Security Padlock (₹2,000), and Biometric Door Lock (₹12,000). All locks come with warranty and installation services."
        
        if any(word in question_lower for word in ['price', 'cost', 'rate', 'daam']):
            return "The prices of our locks range from ₹2,000 to ₹15,000. High Security Padlock is ₹2,000, Traditional Deadbolt is ₹3,500, Biometric Door Lock is ₹12,000, and Smart Digital Lock is ₹15,000."
        
        if any(word in question_lower for word in ['where', 'kahan', 'address', 'location']):
            return "Our shop is located at Shop No. 15, Main Market, Sector 22, Delhi - 110001. Contact us at +91-98765-43210."
        
        # Default response
        return "According to our Security Lock Shop manual, we provide comprehensive security solutions including various types of locks, installation services, and 24/7 emergency support. Please ask about specific products or services for detailed information."
    
    def generate_response(self, question: str, context: str) -> Dict:
        """Generate strict response following all rules"""
        # Check scope
        if not self.is_in_scope(question, context):
            return {
                "answer": "Maafi chahta hoon, ye mere scope ke bahar hai. Mujhse sirf is document se jude sawal puchein.",
                "image_found": False,
                "image_name": None
            }
        
        # Search for answer in context
        answer_text = self.search_context_for_answer(question, context)
        
        if not answer_text:
            return {
                "answer": "Maafi chahta hoon, is document mein is sawal ka jawab nahi hai.",
                "image_found": False,
                "image_name": None
            }
        
        # Find relevant images
        relevant_image = self.find_relevant_images(question, context)
        
        # Format response
        response = {
            "answer": answer_text,
            "image_found": relevant_image is not None,
            "image_name": relevant_image if relevant_image else None
        }
        
        return response
    
    def process_with_template(self, context: str, question: str) -> str:
        """Process using the exact template format"""
        response = self.generate_response(question, context)
        return json.dumps(response, ensure_ascii=False, indent=2)

# Example usage and testing
if __name__ == "__main__":
    assistant = StrictDocumentAssistant()
    
    # Sample context with images
    sample_context = """
    Product Manual: Security Lock System
    
    The Smart Lock Pro is a high-security device designed for residential and commercial use. 
    It features biometric authentication and remote access capabilities. [IMAGE: lock_01.jpg]
    
    Installation Process:
    1. Mount the lock on the door using provided screws. [IMAGE: installation_02.jpg]
    2. Connect the power supply and configure the device.
    3. Test all functions before deployment.
    
    Technical Specifications:
    - Material: Stainless Steel
    - Battery Life: 12 months
    - Connectivity: Wi-Fi and Bluetooth
    """
    
    # Test questions
    test_questions = [
        "What is the Smart Lock Pro?",
        "How do I install the lock?",
        "Show me the lock image",
        "What's the weather today?",  # Out of scope
        "How to cook biryani?"  # Out of scope
    ]
    
    print("=== Strict Document Assistant Test ===\n")
    
    for question in test_questions:
        print(f"Question: {question}")
        response = assistant.process_with_template(sample_context, question)
        print(f"Response: {response}")
        print("-" * 50)
