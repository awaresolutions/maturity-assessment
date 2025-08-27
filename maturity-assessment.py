import streamlit as st
import pandas as pd
import io

# --- Page Configuration ---
st.set_page_config(
    page_title="D&A Maturity Assessment",
    page_icon="📊",
    layout="wide"
)

# --- Assessment Questions and Dimensions ---
# The data is now hardcoded directly into the script
# This is a good practice for apps that need to be standalone
# and not rely on an external data file for deployment.
ASSESSMENT_DATA = """Type,Group,Capability,Description
Capabilities,Foundational Data Capabilities,Data Governance Framework,"Policies and tools for data quality, lineage, ownership, compliance"
Capabilities,Foundational Data Capabilities,Enterprise Data Catalog,"Central registry for data assets, metadata, and discoverability"
Capabilities,Foundational Data Capabilities,Master Data Management (MDM),"Unified reference data across domains (customer, product, provider)"
Capabilities,Foundational Data Capabilities,Data Integration Layer,"ETL/ELT pipelines, API connectors, and batch/stream sync engines"
Capabilities,Foundational Data Capabilities,Data Lake + Warehouse Hybrid,Scalable architecture for structured and unstructured data
Capabilities,Foundational Data Capabilities,Real-Time Data Streaming,"Kafka, Spark, or cloud-native pipelines for event-driven ingestion"
Capabilities,Foundational Data Capabilities,Privacy & Security Toolkit,"Role-based access control, anonymization, encryption at rest/in transit"
Capabilities,Analytics & BI Capabilities,Self-Service BI Platform,"Ad-hoc query tools, dashboard builders, embedded analytics"
Capabilities,Analytics & BI Capabilities,KPI & Metric Layer,"Standardized definitions for business metrics, cross-functional visibility"
Capabilities,Analytics & BI Capabilities,Predictive Analytics Engine,"Regression, classification, and time-series models for forecasting"
Capabilities,Analytics & BI Capabilities,Data Visualization Suite,"Interactive graphs, maps, and storytelling interfaces"
Capabilities,Analytics & BI Capabilities,Embedded Analytics,"In-app insights for customer platforms, employee tools"
Capabilities,Analytics & BI Capabilities,Multi-Touch Attribution,Marketing analytics for channel/path performance
Capabilities,Analytics & BI Capabilities,Operational Reporting,"Real-time SLA, throughput, and utilization dashboards"
Capabilities,AI & Machine Learning Capabilities,ML Platform & MLOps,"Model lifecycle management, CI/CD for experiments and deployment"
Capabilities,AI & Machine Learning Capabilities,Natural Language Processing,"Document classification, entity extraction, summarization, chatbots"
Capabilities,AI & Machine Learning Capabilities,Computer Vision,"Image/video classification, OCR, object tracking"
Capabilities,AI & Machine Learning Capabilities,Generative AI Tools,"Text, image, and code generation; embedding engines; fine-tuning wrappers"
Capabilities,AI & Machine Learning Capabilities,Recommendation Systems,"Personalization engines (product, content, care pathways)"
Capabilities,AI & Machine Learning Capabilities,AI-Augmented Decisioning,"Explainable models for pricing, triage, underwriting, resource allocation"
Capabilities,AI & Machine Learning Capabilities,AI Ethics & Risk Management,"Bias detection, fairness audits, model explainability frameworks"
Capabilities,Infrastructure & Enablers,Cloud-Native Stack,"AWS, Azure, GCP with auto-scaling, serverless compute, cost optimization"
Capabilities,Infrastructure & Enablers,Data Mesh or Fabric Strategy,Federated architecture with domain-driven governance
Capabilities,Infrastructure & Enablers,Digital Twin Simulation,"Virtual modeling for systems, environments, or user behavior"
Capabilities,Infrastructure & Enablers,Identity & Consent Layers,"Unified user identity across systems, consent tracking, preference storage"
Capabilities,Infrastructure & Enablers,Metadata-Driven Orchestration,"Automation powered by schema, lineage, and business logic"
Roles,Strategic Leadership & Governance,Chief Data Officer (CDO),"Owns enterprise data strategy, governance, compliance, monetization"
Roles,Strategic Leadership & Governance,Head of AI / Chief AI Officer,"Oversees AI roadmap, ethics, infrastructure, and innovation partnerships"
Roles,Strategic Leadership & Governance,Director of Data Governance,"Builds policies, data stewardship frameworks, and controls for quality"
Roles,Strategic Leadership & Governance,Enterprise Data Architect,"Designs unified architecture across data warehouses, lakes, APIs"
Roles,Data & Analytics Execution,Data Engineer,"Designs ETL/ELT pipelines, manages data lakes/warehouses"
Roles,Data & Analytics Execution,Analytics Engineer,"Builds semantic layers, KPI definitions, and self-service data models"
Roles,Data & Analytics Execution,Data Analyst,"Performs ad-hoc analysis, dashboards, descriptive reporting"
Roles,Data & Analytics Execution,Business Intelligence Developer,"Builds visualizations, embedded analytics, and executive dashboards"
Roles,Data & Analytics Execution,Data Quality Analyst,"Monitors accuracy, completeness, timeliness, and lineage across sources"
Roles,Data & Analytics Execution,Marketing/Data Attribution Lead,"Measures multi-touch paths, conversion attribution, and funnel impact"
Roles,Data & Analytics Execution,Healthcare Data Analyst,"Claims, EMR, lab data analysis, stratification modeling"
Roles,AI & Applied Intelligence,Machine Learning Engineer,"Develops, trains, and deploys production-grade models"
Roles,AI & Applied Intelligence,MLOps Engineer,"Builds CI/CD pipelines for models, handles monitoring and retraining"
Roles,AI & Applied Intelligence,Data Scientist,"Explores patterns, prototypes models, and conducts statistical analysis"
Roles,AI & Applied Intelligence,Applied AI Scientist,"Uses NLP, computer vision, or generative AI to solve real-world problems"
Roles,AI & Applied Intelligence,Prompt Engineer / LLM Tuner,"Fine-tunes models, configures embeddings, and crafts scalable prompts"
Roles,AI & Applied Intelligence,AI Ethics & Risk Lead,"Manages bias detection, explainability, and governance frameworks"
Roles,AI & Applied Intelligence,AI Product Manager,"Translates business goals into AI capabilities, model selection, UX flows"
Roles,Governance & Enablement,Data Steward,"Ensures metadata hygiene, domain quality, and compliance adherence"
Roles,Governance & Enablement,Metadata & Lineage Specialist,"Manages catalogs, lineage tracking, and discoverability"
Roles,Governance & Enablement,Privacy & Security Analyst,"Handles encryption, role-based access, anonymization protocols"
Roles,Governance & Enablement,Training & Enablement Lead,Scales internal analytics literacy and adoption across functions
Roles,Governance & Enablement,Data Contract Manager,"Tracks SLAs, vendor agreements, and regulatory exposure for shared data"
Processes,Foundational Data Processes,Data Ingestion,"Capture structured/unstructured data via APIs, batch, or streaming"
Processes,Foundational Data Processes,Data Integration & Transformation,"Merge, clean, and standardize data across systems and domains"
Processes,Foundational Data Processes,Master Data Management (MDM),"Maintain authoritative source records for entities (e.g., customers)"
Processes,Foundational Data Processes,Data Quality Monitoring,"Continuously track completeness, validity, consistency of key datasets"
Processes,Foundational Data Processes,Metadata Management,"Catalog and tag data assets for discoverability, lineage, and governance"
Processes,Foundational Data Processes,Data Access Control,Role-based permissions and audit trails for sensitive data usage
Processes,Foundational Data Processes,Data Archiving & Retention,"Lifecycle policies for storage, compliance, and deletion"
Processes,Analytics & BI Processes,KPI Definition & Metric Governance,Standardize business-critical metrics across functions"
Processes,Analytics & BI Processes,Dashboard Development & Management,"Build, publish, and maintain BI dashboards for operational visibility"
Processes,Analytics & BI Processes,Ad-Hoc Analysis Lifecycle,"Define request intake, analysis flow, and stakeholder hand-off"
Processes,Analytics & BI Processes,Funnel Analysis & Attribution,Map conversion paths and assign value across channels"
Processes,Analytics & BI Processes,Reporting Automation,Schedule and auto-distribute recurring analytics reports"
Processes,Analytics & BI Processes,Business Data Exploration,Enable self-service exploration using governed semantic layers"
Processes,AI & Machine Learning Processes,Model Development Lifecycle,"Data prep, experimentation, training, evaluation, and documentation"
Processes,AI & Machine Learning Processes,MLOps / CI/CD,"Deploy models with versioning, rollback, automated retraining"
Processes,AI & Machine Learning Processes,Feature Engineering,Generate and manage reusable inputs for ML models"
Processes,AI & Machine Learning Processes,Prompt Engineering (for GenAI),Iteratively design and tune prompt formats for consistent outputs"
Processes,AI & Machine Learning Processes,Model Explainability & Auditing,Generate human-interpretable rationale for predictions"
Processes,AI & Machine Learning Processes,Model Governance & Approval,"Ethics reviews, compliance validation, and performance thresholding"
Processes,AI & Machine Learning Processes,Drift Detection & Monitoring,Track changes in input distribution or performance degradation"
Processes,Data Governance & Risk Processes,Data Privacy Impact Assessment,"Evaluate data projects for risk, consent, and regulatory exposure"
Processes,Data Governance & Risk Processes,Consent Management,Track and enforce user preferences across systems"
Processes,Data Governance & Risk Processes,Third-Party Data Contracts,Vet and track usage terms of licensed/shared datasets"
Processes,Data Governance & Risk Processes,Compliance Monitoring,"Align data usage with HIPAA, GDPR, CCPA, etc."
Processes,Data Governance & Risk Processes,Security Incident Response,Define protocols for breach reporting and mitigation"
Processes,Data Governance & Risk Processes,Ethical AI Review Board Process,Institutionalize fairness and accountability checks in AI initiatives"
Processes,Strategic & Operational Enablement Processes,Data Literacy & Enablement,Train users to engage with data assets responsibly and effectively"
Processes,Strategic & Operational Enablement Processes,Analytics Intake & Prioritization,"Manage pipeline of stakeholder requests, resourcing, and business value"
Processes,Strategic & Operational Enablement Processes,Vendor & Tool Evaluation,Assess external platforms for D&A capability expansion"
Processes,Strategic & Operational Enablement Processes,Value Realization & ROI Tracking,Link analytics/AI outputs to measurable business outcomes"
Artifacts,Foundational Data Artifacts,Data Dictionary,"Defines all key fields, types, and business meanings"
Artifacts,Foundational Data Artifacts,Data Lineage Maps,Visual trace of data flow across systems and transformations"
Artifacts,Foundational Data Artifacts,Entity-Relationship Diagrams,Logical data model for core tables and domains"
Artifacts,Foundational Data Artifacts,Source-to-Target Mappings,Detailed field-level ETL/ELT mappings"
Artifacts,Foundational Data Artifacts,Data Classification Matrix,"Sensitivity levels (e.g., PHI, PII, public, internal)"
Artifacts,Foundational Data Artifacts,Access Control Lists (ACLs),Role-based permissions across data sets"
Artifacts,Foundational Data Artifacts,Master Data Model,"Golden record for customers, providers, products, etc."
Artifacts,Foundational Data Artifacts,Metadata Catalog Entries,"Tagging, descriptions, owners, refresh cadence"
Artifacts,Analytics & BI Artifacts,KPI Definition Cards,"Metric definitions with formulas, owners, and frequency"
Artifacts,Analytics & BI Artifacts,BI Dashboard Inventory,"List of published dashboards by team, audience, and goals"
Artifacts,Analytics & BI Artifacts,Data Visualization Templates,"Reusable chart types, branding guidelines, layout standards"
Artifacts,Analytics & BI Artifacts,SQL Query Library,"Modular, reusable queries for key metrics and dimensions"
Artifacts,Analytics & BI Artifacts,Reporting Cadence Calendar,Scheduled reporting timelines and ownership"
Artifacts,Analytics & BI Artifacts,Attribution Models,Channel or touchpoint weighting frameworks"
Artifacts,Analytics & BI Artifacts,Funnel Analysis Frameworks,"Drop-off, conversion, and retention layer breakdowns"
Artifacts,AI & Machine Learning Artifacts,Model Cards,"Document model purpose, training data, performance metrics"
Artifacts,AI & Machine Learning Artifacts,Feature Store Catalog,Inventory of features used across models"
Artifacts,AI & Machine Learning Artifacts,Training Data Schemas,"Structure, provenance, labeling, and sampling documentation"
Artifacts,AI & Machine Learning Artifacts,Hyperparameter Logs,"Parameters tested, outcomes, and tuning history"
Artifacts,AI & Machine Learning Artifacts,Bias Audit Reports,"Fairness, demographic impact, and mitigations"
Artifacts,AI & Machine Learning Artifacts,Explainability Dashboards,"SHAP/LIME plots, decision path visualizations"
Artifacts,AI & Machine Learning Artifacts,Drift Monitoring Alerts,Flags for concept drift or performance degradation"
Artifacts,AI & Machine Learning Artifacts,Prompt Templates (for LLMs),"Reusable, tuned prompt formats for GenAI workflows"
Artifacts,Governance & Risk Artifacts,Data Usage Agreements,Legal terms for external/internal data sharing"
Artifacts,Governance & Risk Artifacts,Consent Tracking Logs,Consent status per user or transaction"
Artifacts,Governance & Risk Artifacts,Data Privacy Impact Assessments,Risk evaluation for new data projects"
Artifacts,Governance & Risk Artifacts,Retention & Disposal Policies,Lifecycle control and regulatory compliance"
Artifacts,Governance & Risk Artifacts,Audit Trail Records,"Logs for sensitive queries, data access, and model triggers"
Artifacts,Governance & Risk Artifacts,AI Ethics Framework,"Principles, reviews, approval workflows"
"""

# Store responses in session state to maintain state across reruns
if 'user_responses' not in st.session_state:
    st.session_state['user_responses'] = {}
if 'selected_type' not in st.session_state:
    st.session_state['selected_type'] = None

def load_and_process_data():
    """Loads the CSV data from the hardcoded string and structures it for the assessment app."""
    try:
        data_io = io.StringIO(ASSESSMENT_DATA)
        df = pd.read_csv(data_io)

        assessment_questions = {}
        for _, row in df.iterrows():
            q_type = row['Type']
            group = row['Group']
            capability = row['Capability']
            description = row['Description']
            ratings = ["Not at all", "Partially", "Mostly", "Fully"]

            if q_type not in assessment_questions:
                assessment_questions[q_type] = {}
            if group not in assessment_questions[q_type]:
                assessment_questions[q_type][group] = {}
            
            assessment_questions[q_type][group][f"How would you rate your **{capability}**?"] = {
                "options": ratings,
                "description": description
            }
        return assessment_questions
    except Exception as e:
        st.error(f"Error processing data: {e}")
        return {}

ASSESSMENT_QUESTIONS = load_and_process_data()

# Mapping of a rating to a numerical score (0-3)
RATING_TO_SCORE = {
    "Not at all": 0, "Partially": 1, "Mostly": 2, "Fully": 3
}

# Define maturity levels based on a total score percentage
MATURITY_LEVELS = {
    "Initial": (0, 20),
    "Managed": (21, 40),
    "Defined": (41, 60),
    "Quantitatively Managed": (61, 80),
    "Optimizing": (81, 100)
}

# --- App UI and Logic ---

st.title("Data & Analytics Maturity Assessment")
st.markdown("Answer the questions below to assess your organization's data and analytics maturity.")

# --- Horizontal Navigation UI ---
type_names = list(ASSESSMENT_QUESTIONS.keys())
cols = st.columns(len(type_names))

for i, type_name in enumerate(type_names):
    if cols[i].button(type_name, use_container_width=True):
        st.session_state['selected_type'] = type_name
        st.rerun() # Rerun to update UI immediately

# --- Dynamic Question Display ---
if st.session_state['selected_type']:
    selected_type_data = ASSESSMENT_QUESTIONS[st.session_state['selected_type']]
    
    st.header(st.session_state['selected_type'])
    for group, questions in selected_type_data.items():
        with st.expander(f"**{group}**"):
            for question, details in questions.items():
                st.markdown(question)
                st.caption(f"_{details['description']}_")
                
                selectbox_key = f"{st.session_state['selected_type']}_{question}"
                
                # Get the current value from session state, defaulting to the first option
                current_value = st.session_state['user_responses'].get(selectbox_key, details['options'][0])
                current_index = details['options'].index(current_value)

                # Use st.radio instead of st.selectbox
                st.session_state['user_responses'][selectbox_key] = st.radio(
                    "Your Rating:",
                    options=details['options'],
                    index=current_index,
                    key=selectbox_key,
                    label_visibility="hidden"
                )
        st.markdown("---")

# Button to calculate the results
if st.button("Calculate My Maturity Score", use_container_width=True, type="primary"):
    if not st.session_state['user_responses']:
        st.warning("Please fill out the assessment before calculating your score.")
    else:
        # Calculate scores
        # We need to reload the dataframe inside this block to ensure it's available
        data_io = io.StringIO(ASSESSMENT_DATA)
        df = pd.read_csv(data_io)
        
        dimension_scores = {dimension: 0 for dimension in set(df['Group'].tolist())}
        max_dimension_scores = {dimension: 0 for dimension in set(df['Group'].tolist())}
        
        for _, row in df.iterrows():
            group = row['Group']
            question_text = f"How would you rate your **{row['Capability']}**?"
            selectbox_key = f"{row['Type']}_{question_text}"
            
            # Check if question was answered
            if selectbox_key in st.session_state['user_responses']:
                rating = st.session_state['user_responses'][selectbox_key]
                score = RATING_TO_SCORE.get(rating, 0)
                dimension_scores[group] += score
            
            # Update max possible score for each group
            max_dimension_scores[group] += 3

        total_score = sum(dimension_scores.values())
        max_possible_score = sum(max_dimension_scores.values())
        overall_percentage = (total_score / max_possible_score) * 100 if max_possible_score > 0 else 0

        overall_level = "Unknown"
        for level, (min_score, max_score) in MATURITY_LEVELS.items():
            if min_score <= overall_percentage <= max_score:
                overall_level = level
                break

        # --- Display Results Section ---
        st.header("Assessment Results")
        st.info(f"Your organization's overall data & analytics maturity level is: **{overall_level}**")
        st.metric(label="Overall Score", value=f"{total_score}/{max_possible_score} ({overall_percentage:.1f}%)")

        st.subheader("Maturity Score by Dimension")
        
        scores_data = []
        for group in dimension_scores.keys():
            score = dimension_scores[group]
            max_score = max_dimension_scores[group]
            score_percent = (score / max_score) * 100 if max_score > 0 else 0
            scores_data.append({
                'Dimension': group,
                'Score': score,
                'Max Score': max_score,
                'Score (%)': score_percent
            })

        scores_df = pd.DataFrame(scores_data)
        
        st.bar_chart(scores_df, x='Dimension', y='Score (%)')

        st.subheader("Interpretation & Recommendations")
        if overall_level == "Initial":
            st.markdown("Your organization is at the **Initial** level. Data is likely managed in silos, with inconsistent processes and limited use for decision-making. Focus on establishing a formal data strategy, defining roles, and improving data quality.")
        elif overall_level == "Managed":
            st.markdown("Your organization is at the **Managed** level. Basic data governance and infrastructure are in place, but processes may still be ad-hoc. Focus on standardizing procedures, increasing data accessibility, and expanding data literacy.")
        elif overall_level == "Defined":
            st.markdown("Your organization is at the **Defined** level. You have formalized processes and defined roles, but may lack a cohesive, integrated approach. Focus on integrating technology stacks, building a strong data culture, and measuring business impact.")
        elif overall_level == "Quantitatively Managed":
            st.markdown("Your organization is at the **Quantitatively Managed** level. You have robust systems and a mature culture. Your next step is to use advanced analytics and automation to optimize processes and drive innovation.")
        elif overall_level == "Optimizing":
            st.markdown("Your organization is at the **Optimizing** level. Data and analytics are a core part of your business strategy, driving continuous improvement and innovation. Maintain this advantage by exploring cutting-edge technologies and advanced analytics.")
