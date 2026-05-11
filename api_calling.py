from google import genai
from dotenv import load_dotenv
import streamlit as st
import os
from PIL import Image

#loading environment variable
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

def dubug_code_hints(images):
    prompt = """From the given images, identify the error tell details about the error and provide hints (not direct code)to the user to solve the error...make sure to add necessary markdown to diffentiate different section"""
    response = client.models.generate_content(model="gemini-3-flash-preview",
                                   contents=[images, prompt])
    
    return response.text

def debug_code_solution(images):
    prompt = """From the given images, identify the error tell details about the error and provide exact solution with code to the user to solve the error...make sure to add necessary markdown to diffentiate different section"""
    response = client.models.generate_content(model="gemini-3-flash-preview",
                                   contents=[images, prompt])
    
    return response.text