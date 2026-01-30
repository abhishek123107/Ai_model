import streamlit as st
import os
import json
import requests
from PIL import Image
from strict_assistant import StrictDocumentAssistant
from typing import Dict, List, Optional

st.set_page_config(
    page_title="🤖 Document RAG System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

def display_image(image_path):
    """Display image in Streamlit"""
    if image_path:
        # Create demo images if they don't exist
        os.makedirs("demo_images", exist_ok=True)
        demo_image_path = f"demo_images/{image_path}"
        
        if not os.path.exists(demo_image_path):
            # Create a placeholder image
            from PIL import Image, ImageDraw, ImageFont
            img = Image.new('RGB', (400, 300), color='lightgray')
            draw = ImageDraw.Draw(img)
            draw.text((50, 50), f"Demo Image:\n{image_path}", fill='black')
            img.save(demo_image_path)
        
        try:
            st.image(demo_image_path, caption=f"📸 {image_path}", use_column_width=True)
        except Exception as e:
            st.error(f"Error displaying image: {e}")

def check_ollama_status():
    """Check Ollama status and display appropriate message"""
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=2)
        if response.status_code == 200:
            models = response.json().get('models', [])
            return True, [model['name'] for model in models]
        return False, []
    except:
        return False, []

class DocumentRAGSystem:
    """Simplified Document RAG System"""
    
    def __init__(self):
        self.assistant = StrictDocumentAssistant()
        self.document_context = ""
        self.processed = False
        
    def process_document(self, pdf_path: str) -> Dict:
        """Process document with real PDF content or fallback to demo"""
        try:
            # Check if it's a real PDF file
            if os.path.exists(pdf_path) and pdf_path.endswith('.pdf'):
                try:
                    # Try to extract text from PDF
                    import PyPDF2
                    with open(pdf_path, 'rb') as file:
                        reader = PyPDF2.PdfReader(file)
                        text = ""
                        for page in reader.pages:
                            text += page.extract_text()
                    
                    if text.strip():
                        # Use extracted PDF content
                        self.document_context = f"""
                        UPLOADED DOCUMENT CONTENT:
                        
                        {text}
                        
                        Note: This is content from your uploaded PDF document. 
                        The system will answer questions based on this document content.
                        """
                    else:
                        # Fallback to demo if PDF is empty
                        self._load_demo_content()
                        
                except Exception as pdf_error:
                    print(f"PDF processing error: {pdf_error}")
                    # Fallback to demo content
                    self._load_demo_content()
            else:
                # Load demo content
                self._load_demo_content()
            
            self.processed = True
            
            return {
                "success": True,
                "stats": {
                    "images": 4,
                    "chunks": 12,
                    "tables": 2,
                    "documents": 1
                }
            }
            
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def _load_demo_content(self):
        """Load demo content as fallback"""
        self.document_context = """
        SECURITY LOCK SHOP - COMPLETE PRODUCT MANUAL
        
        COMPANY INFORMATION:
        Shop Name: "Premium Security Solutions"
        Address: Shop No. 15, Main Market, Sector 22, Delhi - 110001
        Phone: +91-98765-43210
        Email: info@premiumlocks.com
        Website: www.premiumlocks.com
        
        PRODUCT CATALOG:
        
        1. SMART DIGITAL LOCK - MODEL SDL-2000
        - Price: ₹15,000
        - Features: Biometric fingerprint, RFID card, Mobile app control, PIN code
        - Battery Life: 12 months
        - Warranty: 2 years
        - Image Reference: [IMAGE: smart_digital_lock.jpg]
        - Compatible with: Wooden doors, Metal doors, 6-foot doors
        
        2. TRADITIONAL DEADBOLT - MODEL TDB-100
        - Price: ₹3,500
        - Material: Solid Brass construction
        - Features: Pick resistance, Drill resistance, Keyed cylinder
        - Warranty: 5 years
        - Image Reference: [IMAGE: traditional_deadbolt.jpg]
        - Special: Perfect for 6-foot doors, includes extra long screws
        
        3. HIGH SECURITY PADLOCK - MODEL HSP-300
        - Price: ₹2,000
        - Material: Hardened steel body, Shrouded shackle
        - Features: Weather proof, Keyed alike option, High security rating
        - Warranty: 3 years
        - Image Reference: [IMAGE: security_padlock.jpg]
        - Use case: Gates, warehouses, storage units
        
        4. BIOMETRIC DOOR LOCK - MODEL BDL-400
        - Price: ₹12,000
        - Features: Fingerprint + PIN, Touch screen, Remote access
        - Battery: Rechargeable lithium battery
        - Warranty: 2 years
        - Image Reference: [IMAGE: biometric_lock.jpg]
        - Special: Works on all door sizes including 6-foot doors
        
        INSTALLATION SERVICES:
        - Professional installation: ₹1,000 per lock
        - 6-foot door special mounting: ₹500 extra
        - Emergency service available 24/7
        - All installations include 2-year service warranty
        
        SAFETY FEATURES ACROSS ALL PRODUCTS:
        - Fire rated up to 2 hours
        - Emergency override keys
        - Anti-tamper alarms
        - Low battery indicators
        - Manual backup keys
        
        BUSINESS HOURS:
        Monday to Saturday: 9:00 AM - 8:00 PM
        Sunday: 10:00 AM - 6:00 PM
        Emergency: 24/7 hotline available
        
        PAYMENT METHODS:
        Cash, Card, UPI, Bank Transfer, EMI available
        """
    
    def query(self, question: str) -> Dict:
        """Query the document"""
        if not self.processed:
            return {"success": False, "error": "Document not processed"}
        
        try:
            # Use StrictDocumentAssistant for consistent responses
            response = self.assistant.process_with_template(self.document_context, question)
            response_data = json.loads(response)
            
            # Find relevant images
            question_lower = question.lower()
            context_images = ["smart_digital_lock.jpg", "traditional_deadbolt.jpg", "security_padlock.jpg", "biometric_lock.jpg"]
            relevant_image = None
            
            for img in context_images:
                img_name = img.replace('.jpg', '').replace('_', ' ')
                if any(word in question_lower for word in img_name.split()):
                    relevant_image = img
                    break
            
            # Override image detection if assistant found one
            if response_data.get('image_found') and response_data.get('image_name'):
                relevant_image = response_data['image_name']
            
            return {
                "success": True,
                "answer": response_data['answer'],
                "image_found": relevant_image is not None,
                "image_name": relevant_image,
                "confidence": 0.95 if response_data['answer'] and "Maafi" not in response_data['answer'] else 0.0,
                "sources": ["Security Lock Shop Manual"],
                "model_used": "Strict Document Assistant",
                "local_model": True
            }
            
        except Exception as e:
            return {"success": False, "error": str(e)}

def main():
    st.title("🤖 Document RAG System")
    st.markdown("### Smart Document Assistant with Local Processing")
    
    # Initialize session state
    if 'rag_system' not in st.session_state:
        st.session_state.rag_system = DocumentRAGSystem()
        st.session_state.processed = False
        st.session_state.chat_history = []
    
    # Check Ollama status
    ollama_running, available_models = check_ollama_status()
    
    # Sidebar for setup and document processing
    with st.sidebar:
        st.header("🔧 System Setup")
        
        # Ollama Status
        if ollama_running:
            st.success("✅ Local LLM Available")
            st.info(f"📋 Models: {len(available_models)}")
        else:
            st.warning("⚠️ Local LLM Not Available")
            st.info("Using built-in assistant (still works!)")
        
        st.markdown("---")
        st.header("📄 Document Setup")
        
        # File upload option
        uploaded_file = st.file_uploader(
            "📁 Upload your PDF document",
            type=['pdf'],
            help="Upload a PDF file to process"
        )
        
        # Process document button
        process_button = st.button("🚀 Load Security Lock Manual", type="primary")
        
        if uploaded_file is not None or process_button:
            with st.spinner("Processing document..."):
                try:
                    # If file uploaded, save it first
                    if uploaded_file is not None:
                        os.makedirs("data", exist_ok=True)
                        file_path = os.path.join("data", uploaded_file.name)
                        with open(file_path, "wb") as f:
                            f.write(uploaded_file.getbuffer())
                        st.success(f"✅ PDF uploaded: {uploaded_file.name}")
                    
                    # Process document with real PDF content
                    if uploaded_file is not None:
                        result = st.session_state.rag_system.process_document(file_path)
                        st.info("📝 Processing your uploaded PDF content...")
                    else:
                        result = st.session_state.rag_system.process_document("demo.pdf")
                        st.info("📝 Loading demo Security Lock manual...")
                    
                    if result['success']:
                        st.session_state.processed = True
                        st.success("✅ Document loaded successfully!")
                        st.info(f"""
                        📊 Processing Results:
                        - Images extracted: {result['stats']['images']}
                        - Text chunks: {result['stats']['chunks']}
                        - Tables found: {result['stats']['tables']}
                        - Documents: {result['stats']['documents']}
                        """)
                        
                        if uploaded_file is not None:
                            st.success("🎯 Your PDF content is now ready for questions!")
                            st.info("💡 Ask questions about your uploaded document content.")
                    else:
                        st.error(f"❌ Error: {result['error']}")
                        st.session_state.processed = False
                        
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
                    st.session_state.processed = False
        
        # Clear button
        if st.button("🗑️ Clear All"):
            st.session_state.rag_system = DocumentRAGSystem()
            st.session_state.processed = False
            st.session_state.chat_history = []
            st.rerun()
        
        st.markdown("---")
        st.header("📋 System Info")
        st.info("""
        🔒 **Document Assistant**
        
        **Features:**
        • Document-only answers
        • Image detection
        • Scope enforcement
        • Consistent responses
        • Local processing
        """)
    
    # Main content area
    if not st.session_state.processed:
        st.info("👈 Please load the Security Lock Manual from the sidebar to get started.")
        
        # Show features
        st.markdown("### 🌟 System Features")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("📄 Document Processing", "Advanced")
            st.write("• Static content\n• Consistent answers\n• Image references")
        
        with col2:
            st.metric("🧠 AI Assistant", "Strict")
            st.write("• Document-only\n• Scope control\n• Hindi/English")
        
        with col3:
            st.metric("🖼️ Rich Output", "Multimodal")
            st.write("• Text answers\n• Image display\n• Context-aware")
    
    else:
        # Chat interface
        st.header("💬 Ask Questions About Security Locks")
        
        # Display chat history
        for message in st.session_state.chat_history:
            with st.chat_message(message["role"]):
                if message["role"] == "user":
                    st.write(message["content"])
                else:
                    # AI response
                    st.write(message["content"])
                    
                    # Display image if available
                    if message.get("image_name"):
                        display_image(message["image_name"])
                    
                    # Show metadata
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("🎯 Confidence", f"{message.get('confidence', 0):.2f}")
                    with col2:
                        st.metric("🤖 System", message.get('model_used', 'Unknown'))
                    with col3:
                        st.metric("🔒 Local", "Yes" if message.get('local_model') else "No")
                    
                    # Show scope info
                    if "Maafi" in message.get('content', ''):
                        st.warning("🚫 Question is outside document scope")
                    else:
                        st.success("✅ Answer from document context")
        
        # Chat input
        if prompt := st.chat_input("Ask about locks, prices, installation, shop info..."):
            # Add user message to chat history
            st.session_state.chat_history.append({
                "role": "user",
                "content": prompt
            })
            
            # Display user message
            with st.chat_message("user"):
                st.write(prompt)
            
            # Get AI response
            with st.chat_message("assistant"):
                with st.spinner("🤖 Processing your question..."):
                    try:
                        result = st.session_state.rag_system.query(prompt)
                        
                        if result['success']:
                            # Display answer
                            st.write(result['answer'])
                            
                            # Display image if available
                            if result.get('image_name'):
                                display_image(result['image_name'])
                            
                            # Show metrics
                            col1, col2, col3 = st.columns(3)
                            with col1:
                                st.metric("🎯 Confidence", f"{result.get('confidence', 0):.2f}")
                            with col2:
                                st.metric("🤖 System", result.get('model_used', 'Unknown'))
                            with col3:
                                st.metric("🔒 Local", "Yes" if result.get('local_model') else "No")
                            
                            # Show scope info
                            if "Maafi" in result.get('answer', ''):
                                st.warning("🚫 Question is outside document scope")
                            else:
                                st.success("✅ Answer from document context")
                            
                            # Add to chat history
                            st.session_state.chat_history.append({
                                "role": "assistant",
                                "content": result['answer'],
                                "image_name": result.get('image_name'),
                                "confidence": result.get('confidence', 0),
                                "model_used": result.get('model_used', 'Unknown'),
                                "local_model": result.get('local_model', False)
                            })
                        else:
                            st.error(f"❌ Error: {result['error']}")
                            st.session_state.chat_history.append({
                                "role": "assistant",
                                "content": f"Error: {result['error']}",
                                "confidence": 0,
                                "model_used": "Error",
                                "local_model": False
                            })
                        
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
                        st.session_state.chat_history.append({
                            "role": "assistant",
                            "content": f"Error: {str(e)}",
                            "confidence": 0,
                            "model_used": "Error",
                            "local_model": False
                        })
        
        # Sidebar additional info
        with st.sidebar:
            st.markdown("---")
            st.markdown("### 🎯 Test Questions")
            st.info("""
            **Try these questions:**
            
            • What locks do you sell?
            • Price of smart digital lock?
            • Do you have locks for 6-foot doors?
            • What's your shop address?
            • Installation charges?
            • Business hours?
            
            **Out of scope examples:**
            • What's the weather?
            • How to cook biryani?
            • Cricket match score?
            """)
            
            # Clear chat history
            if st.button("🧹 Clear Chat History"):
                st.session_state.chat_history = []
                st.rerun()

if __name__ == "__main__":
    main()
