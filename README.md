# 🌿 SkinWise – Personalized Skincare Guidance & Product Recommendation

**An Agentic AI-powered skincare assistant that helps users discover suitable skincare products and build personalized routines based on their skin type, concerns, preferences, and budget.**

## 📌 About the Project

Choosing the right skincare products can be confusing due to the wide variety of products, complex ingredients, conflicting recommendations, and different price ranges.

**SkinWise** is an Agentic AI-based skincare recommendation system designed to simplify this process.

It uses conversational AI, Retrieval-Augmented Generation (RAG), and specialized AI tools to understand user requirements, retrieve relevant skincare knowledge, verify ingredient compatibility, calculate product costs, and generate personalized morning and evening skincare routines.

Unlike traditional recommendation systems that rely on fixed filters or generic suggestions, SkinWise follows a multi-step reasoning and verification approach to provide more relevant and explainable recommendations.

## 🎯 Key Features

- **Personalized Skincare Recommendations:** Understands skin type, concerns, preferences, existing products, and budget.
- **AI-Powered Conversations:** Allows users to interact naturally without filling out lengthy forms.
- **RAG-Based Knowledge Retrieval:** Retrieves relevant information from a curated skincare knowledge base.
- **Ingredient Analysis:** Provides information about skincare ingredients, their benefits, usage, and precautions.
- **Ingredient Compatibility Checking:** Identifies potential conflicts between products and ingredients.
- **Budget-Based Filtering:** Recommends suitable products while keeping the total estimated cost within the user's budget.
- **AM & PM Routine Generation:** Organizes recommended products into morning and evening skincare routines.
- **Explainable Recommendations:** Explains why each product is suggested and how it fits into the user's routine.
- **Safety Awareness:** Maintains a non-diagnostic approach and encourages professional consultation when necessary.

## 🧠 Agentic AI Architecture

SkinWise follows a layered architecture consisting of four major components:

1. **Presentation Layer:** Streamlit-based conversational interface for collecting user requirements and displaying recommendations.
2. **Orchestration & Reasoning Layer:** An AI agent that understands user intent, plans tasks, selects tools, and synthesizes results.
3. **Execution & Retrieval Layer:** Specialized Python tools and a RAG pipeline for product searches, ingredient analysis, budget calculations, and compatibility verification.
4. **Knowledge & Data Layer:** A curated skincare knowledge base and structured product dataset.

### System Workflow

User Input → Profile Understanding → RAG Knowledge Retrieval → AI Agent Reasoning → Tool Execution → Product Verification → Routine Generation → Final Recommendation

## 🛠️ Specialized AI Tools

SkinWise uses five specialized tools to improve recommendation accuracy and reliability.

| Tool | Function |
|---|---|
| Product Search Tool | Finds products based on skin type, concerns, ingredients, and price. |
| Ingredient Information Tool | Retrieves ingredient benefits, usage guidance, and precautions. |
| Budget Calculator | Calculates total product cost and checks budget limits. |
| Safety & Compatibility Checker | Identifies potential ingredient conflicts and compatibility concerns. |
| Routine Builder | Organizes selected products into AM and PM skincare routines. |

## 🔍 Retrieval-Augmented Generation (RAG)

SkinWise integrates a RAG pipeline to ground AI-generated recommendations in curated skincare information.

The RAG workflow includes:

1. Collecting skincare guidelines, ingredient information, FAQs, and product information.
2. Cleaning and preprocessing the collected information.
3. Splitting documents into smaller, meaningful text chunks.
4. Generating embeddings for semantic representation.
5. Storing embeddings in a vector database such as Chroma or FAISS.
6. Retrieving relevant information based on user queries.
7. Providing retrieved context to the AI agent for grounded responses.

This approach helps reduce unsupported product claims and improves the reliability of skincare recommendations.

## 💻 Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| AI / LLM | Tool-calling capable LLM |
| Agent Framework | LangChain / LangGraph |
| Frontend | Streamlit |
| Vector Database | Chroma / FAISS |
| Data Storage | JSON / CSV |
| RAG Pipeline | Retrieval-Augmented Generation |
| Backend | Python |

*The final model, APIs, and deployment configuration depend on the implementation.*

## 💡 Example Use Case

**User Input:**

"I have oily and acne-prone skin with a budget of ₹2,000. I already have a gentle cleanser. Can you suggest a morning and evening skincare routine?"

**How SkinWise Responds:**

1. Understands the user's skin type, concern, existing product, and budget.
2. Retrieves relevant information about ingredients suitable for the user's requirements.
3. Searches for relevant skincare products.
4. Checks ingredient compatibility and potential conflicts.
5. Calculates the total estimated product cost.
6. Builds separate morning and evening routines.
7. Explains the recommendations and provides appropriate safety guidance.

## 🔐 Privacy & Responsible AI

SkinWise follows a responsible AI approach:

- Designed for educational skincare guidance, not medical diagnosis.
- Does not replace professional dermatological consultation.
- Uses read-only recommendation tools.
- Does not facilitate product purchases or financial transactions.
- Uses session-level user profiling rather than permanent storage of personal health information in the proposed prototype.
- Includes safety disclaimers and appropriate professional referral guidance.

## 👥 Project Team

| Team Member | Role |
|---|---|
| Aditya Sharma | Project Lead & Architecture |
| Mahesh Gehlot | Agent Development & Orchestration |
| Sneha Jadoun | RAG / Knowledge Base & Data |
| Swadha Saxena | Frontend & User Interface |
| Vagisha Singh Kapasia | Evaluation, Documentation & Testing |

## 🚀 Project Objectives

- Develop an Agentic AI system capable of understanding personalized skincare requirements.
- Build a curated skincare knowledge base using RAG.
- Integrate specialized tools for product discovery and verification.
- Generate personalized skincare routines within budget constraints.
- Improve transparency and explainability in AI-powered recommendations.
- Evaluate recommendation relevance, tool execution, safety compliance, and user experience.

## 📈 Expected Outcomes

SkinWise aims to demonstrate how Agentic AI can improve consumer decision-making through conversational interaction, knowledge retrieval, multi-step reasoning, and specialized tool execution.

The project focuses on making skincare recommendations more personalized, explainable, budget-conscious, and safety-aware.

## ⚠️ Disclaimer

SkinWise is an educational skincare decision-support prototype. It does not diagnose skin conditions, prescribe treatments, or replace advice from a qualified dermatologist. Product prices and availability are approximate reference information.

## 📄 Project Documentation

This repository is associated with the academic project:

**SkinWise: Personalized Skincare Assistance and Recommendation of Products**

Developed as part of the **Agentic AI for Enterprise** group project.

---

⭐ If you find this project interesting, consider giving the repository a star!
