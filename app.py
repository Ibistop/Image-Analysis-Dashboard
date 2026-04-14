import streamlit as st
import os
from PIL import Image
import io
import base64
from dotenv import load_dotenv

# Try to import opengradient - handle if not installed yet
try:
    from opengradient import LLM, ModelHub
    OPENGRADIENT_AVAILABLE = True
except ImportError:
    OPENGRADIENT_AVAILABLE = False

# Load environment variables
load_dotenv()

# Initialize Streamlit page config
st.set_page_config(
    page_title="Image Analysis Dashboard",
    page_icon="🖼️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize OpenGradient client
def get_llm_client():
    if not OPENGRADIENT_AVAILABLE:
        st.error("⚠️ OpenGradient SDK not installed. Please run: pip install opengradient")
        st.info("After installation, please restart the app.")
        st.stop()
    
    api_key = os.getenv("OPENGRADIENT_API_KEY")
    if not api_key:
        st.error("⚠️ OPENGRADIENT_API_KEY not found. Please set it in your .env file")
        st.stop()
    
    # Initialize LLM with the API key
    llm = LLM(api_key=api_key)
    return llm

# Title and description
st.title("🖼️ Image Analysis Dashboard")
st.markdown("Upload an image to analyze it using OpenGradient's distributed AI models")

# Sidebar configuration
with st.sidebar:
    st.header("⚙️ Settings")
    analysis_type = st.multiselect(
        "Select Analysis Types:",
        options=["Object Detection", "Image Description", "Scene Analysis", "Text Extraction"],
        default=["Image Description"]
    )
    model_choice = st.selectbox(
        "Select Model:",
        options=["gpt-4-vision", "claude-vision", "llava-vision"],
        help="Choose which model to use for analysis"
    )
    
    st.divider()
    st.markdown("### About")
    st.info("This dashboard uses OpenGradient for distributed inference, ensuring fast and reliable image analysis at scale.")

# Main content area
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.subheader("📤 Upload Image")
    uploaded_file = st.file_uploader(
        "Choose an image file",
        type=["jpg", "jpeg", "png", "webp", "bmp"],
        help="Supported formats: JPG, PNG, WebP, BMP"
    )
    
    if uploaded_file is not None:
        # Display the uploaded image
        image = Image.open(uploaded_file)
        st.image(image, use_column_width=True, caption="Uploaded Image")
        
        # Show image info
        st.caption(f"Size: {image.size[0]}x{image.size[1]}px | Format: {image.format}")

with col2:
    st.subheader("🔍 Analysis Results")
    
    if uploaded_file is not None:
        if st.button("🚀 Analyze Image", type="primary", use_container_width=True):
            with st.spinner("🔄 Analyzing image..."):
                try:
                    # Initialize OpenGradient LLM client
                    llm = get_llm_client()
                    
                    # Convert image to base64 for API
                    buffer = io.BytesIO()
                    image.save(buffer, format="PNG")
                    image_base64 = base64.b64encode(buffer.getvalue()).decode()
                    
                    # Prepare analysis prompts
                    results = {}
                    
                    for analysis in analysis_type:
                        if analysis == "Object Detection":
                            prompt = "List all objects, people, animals, or items visible in this image. For each object, describe its location and approximate size."
                        elif analysis == "Image Description":
                            prompt = "Provide a detailed, comprehensive description of this image. Include the main subject, background, colors, mood, and any text visible."
                        elif analysis == "Scene Analysis":
                            prompt = "Analyze the scene composition. What type of location is this? What is the lighting? What is the overall mood or atmosphere?"
                        elif analysis == "Text Extraction":
                            prompt = "Extract any visible text from this image. Preserve the layout and formatting as much as possible."
                        
                        # Create message with image for LLM
                        # Note: Format depends on OpenGradient LLM API - adjust as needed
                        messages = [
                            {
                                "role": "user",
                                "content": f"{prompt}\n\nImage (base64): {image_base64[:100]}..."  # Truncated for display
                            }
                        ]
                        
                        try:
                            # Call OpenGradient LLM API
                            response = llm.generate(
                                model="gpt-4-vision",
                                messages=messages,
                                temperature=0.7
                            )
                            results[analysis] = response if isinstance(response, str) else response.get('content', str(response))
                        except Exception as e:
                            results[analysis] = f"Error: {str(e)}"
                    
                    # Display results
                    st.success("✅ Analysis complete!")
                    
                    for analysis_type, result in results.items():
                        with st.expander(f"📋 {analysis_type}", expanded=True):
                            st.write(result)
                    
                    # Export option
                    st.divider()
                    if st.button("💾 Export Results as Text"):
                        export_text = "IMAGE ANALYSIS REPORT\n" + "="*50 + "\n\n"
                        for analysis_type, result in results.items():
                            export_text += f"{analysis_type}\n{'-'*30}\n{result}\n\n"
                        
                        st.download_button(
                            label="Download Report",
                            data=export_text,
                            file_name="image_analysis_report.txt",
                            mime="text/plain"
                        )
                
                except Exception as e:
                    st.error(f"❌ Error during analysis: {str(e)}")
                    st.info("Make sure your OPENGRADIENT_API_KEY is set correctly and you have network connectivity.")
    
    else:
        st.info("👈 Upload an image to get started")

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: gray; font-size: 12px; margin-top: 20px;'>
    Powered by OpenGradient | Deployed with Streamlit
</div>
""", unsafe_allow_html=True)
