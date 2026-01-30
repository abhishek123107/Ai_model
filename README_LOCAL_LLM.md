# 🤖 Local LLM RAG System

Complete local AI system with open source models for document processing and multimodal responses.

## 🎯 Key Features

### 1. **Strict Scope Control**
- ✅ Answers ONLY from uploaded documents
- ✅ Rejects out-of-scope questions with specific message
- ✅ "Maafi chahta hoon, ye mere scope ke bahar hai. Mujhse sirf is document se jude sawal puchein."

### 2. **Multimodal Output**
- ✅ Text answers with image references
- ✅ Automatic image detection from documents
- ✅ Image display alongside text responses
- ✅ Format: [IMAGE: filename.jpg] recognition

### 3. **Local Open Source**
- ✅ 100% local processing (no internet required)
- ✅ Uses Ollama with Llama 3.2 model
- ✅ No API costs or privacy concerns
- ✅ Complete control over data

## 🚀 Setup Instructions

### Step 1: Install Ollama
```bash
# Download and install Ollama
# Visit: https://ollama.ai/download

# For Windows:
# Download .exe file and install

# For Mac:
brew install ollama

# For Linux:
curl -fsSL https://ollama.ai/install.sh | sh
```

### Step 2: Start Ollama
```bash
# Start Ollama service
ollama serve
```

### Step 3: Download Model
```bash
# Download Llama 3.2 model (3B parameter - lightweight)
ollama pull llama3.2:3b

# Or download larger model for better quality
ollama pull llama3.2:8b
```

### Step 4: Run the Application
```bash
# Option 1: Streamlit Interface (Recommended)
streamlit run local_streamlit_app.py

# Option 2: Test Local LLM Setup
python local_llm_setup.py
```

## 📁 File Structure

```
mySmartAi/
├── local_llm_setup.py          # Core local LLM management
├── local_streamlit_app.py      # Streamlit UI for local LLM
├── strict_assistant.py         # Scope control logic
├── demo_images/               # Demo images folder
├── README_LOCAL_LLM.md        # This file
└── data/                      # Document storage
```

## 🎮 Usage Guide

### 1. Start the System
1. Install and start Ollama
2. Download Llama model
3. Run `streamlit run local_streamlit_app.py`
4. Open `http://localhost:8501`

### 2. Process Document
1. Click "Load Demo Document" in sidebar
2. System processes security lock shop manual
3. Extracts text and image references

### 3. Ask Questions

#### ✅ **In-Scope Questions** (Will get answers):
- "What types of locks do you have?"
- "Show me the smart digital lock"
- "How much does the traditional deadbolt cost?"
- "Do you have locks for 6-foot doors?"
- "What's your shop address?"

#### ❌ **Out-of-Scope Questions** (Will be rejected):
- "What's the weather today?"
- "How to cook biryani?"
- "Who won the cricket match?"
- "Tell me about politics"

### 4. Multimodal Responses
- Questions about products show relevant images
- Text answers include image filenames
- Images displayed alongside responses

## 🔧 Technical Details

### Local LLM Integration
```python
# Uses Ollama API
POST http://localhost:11434/api/generate
{
  "model": "llama3.2:3b",
  "prompt": "Context + Question + Instructions",
  "stream": false
}
```

### Scope Control Logic
```python
# Strict document-only responses
if question_outside_context:
    return "Maafi chahta hoon, ye mere scope ke bahar hai..."
else:
    return document_based_answer
```

### Image Detection
```python
# Pattern matching for images
image_pattern = r'\[IMAGE:\s*([^\]]+)\.jpg\]'
# Extracts: smart_digital_lock.jpg, traditional_deadbolt.jpg
```

## 📊 Demo Document Content

The system includes a demo security lock shop manual with:

### Products:
1. **Smart Digital Lock** - Model SDL-2000
   - Features: Biometric, RFID, Mobile App
   - Image: [IMAGE: smart_digital_lock.jpg]

2. **Traditional Deadbolt** - Model TDB-100
   - Features: Solid Brass, 6-Foot Door Compatible
   - Image: [IMAGE: traditional_deadbolt.jpg]

3. **Security Padlock** - Model HSP-300
   - Features: Hardened Steel, Weather Proof
   - Image: [IMAGE: security_padlock.jpg]

### Services:
- Professional installation
- 6-foot door mounting hardware
- 2-year warranty

## 🎯 Benefits

### ✅ **Advantages:**
- **100% Private**: No data leaves your computer
- **No API Costs**: Free open source models
- **Always Available**: No internet dependency
- **Customizable**: Modify prompts and behavior
- **Secure**: Complete control over data

### ⚠️ **Considerations:**
- **Hardware Requirements**: Needs decent RAM/CPU
- **Model Size**: Larger models need more resources
- **Setup Time**: Initial Ollama setup required

## 🔍 Troubleshooting

### Common Issues:

#### 1. "Ollama Not Running"
```bash
# Solution: Start Ollama
ollama serve
```

#### 2. "Model Not Found"
```bash
# Solution: Download model
ollama pull llama3.2:3b
```

#### 3. "Port Already in Use"
```bash
# Solution: Kill existing process
# Windows:
netstat -ano | findstr :11434
taskkill /PID <PID> /F

# Mac/Linux:
lsof -ti:11434 | xargs kill -9
```

#### 4. "Slow Response"
```bash
# Solution: Use smaller model
ollama pull llama3.2:1b  # Even smaller
```

## 🚀 Advanced Usage

### Custom Models
```bash
# Try different models
ollama pull mistral:7b
ollama pull codellama:7b
ollama pull phi3:mini
```

### Batch Processing
```python
# Process multiple documents
for pdf_file in pdf_files:
    rag_system.process_document(pdf_file)
    responses = rag_system.batch_query(questions)
```

### Custom Prompts
```python
# Modify system prompts in local_llm_setup.py
system_prompt = """
You are a strict document assistant.
Answer only from the provided context.
If outside scope, say: "Maafi chahta hoon..."
"""
```

## 📈 Performance

### Model Comparison:
| Model | Size | Speed | Quality | RAM Usage |
|-------|------|-------|---------|-----------|
| llama3.2:1b | 1B | ⚡ Fast | Good | ~2GB |
| llama3.2:3b | 3B | 🚀 Fast | Very Good | ~4GB |
| llama3.2:8b | 8B | 🐢 Medium | Excellent | ~8GB |

### Recommended Setup:
- **Minimum**: 8GB RAM, llama3.2:1b
- **Good**: 16GB RAM, llama3.2:3b
- **Best**: 32GB RAM, llama3.2:8b

## 🎉 Success Criteria Met

✅ **Strict Scope**: Document-only answers with rejection message  
✅ **Multimodal**: Text + image responses  
✅ **Local Open Source**: Llama 3.2 running locally  
✅ **UI Interface**: Streamlit web interface  
✅ **Image Detection**: Automatic [IMAGE: filename.jpg] extraction  
✅ **No Dependencies**: Works without external APIs  

**🎯 Project Complete! Local LLM RAG System ready for use.**
