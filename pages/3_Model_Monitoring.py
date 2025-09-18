import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from sklearn.metrics import confusion_matrix, roc_curve, auc, accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
from server.utils import (
    load_model_with_rating,
    load_model_without_rating,
    load_poc_data,
    load_train_performance,
    set_page_config_default,
    apply_custom_css
)

set_page_config_default()
st.set_page_config(page_title="Model Monitoring", layout="wide")
apply_custom_css()


st.markdown('<h2 class="sub-header">Model Monitoring</h2>', unsafe_allow_html=True)

model = load_model_with_rating()
model_nr = load_model_without_rating()

_, _, df_test = load_poc_data()
# df_test = df_poc_data[df_poc_data['date'] == df_poc_data['date'].max()] # Assuming POC_2 is the latest data
X_test = df_test.drop(columns=['is_correct'])
y_test = df_test['is_correct']

y_test_pred_pkl = model.predict(X_test)
y_test_pred_proba_pkl = model.predict_proba(X_test)[:, 1]

y_test_pred_nr = model_nr.predict(X_test)
y_test_pred_proba_nr = model_nr.predict_proba(X_test)[:, 1]

fpr_with, tpr_with, _ = roc_curve(y_test, y_test_pred_proba_pkl)
roc_auc_with = auc(fpr_with, tpr_with)

fpr_nr, tpr_nr, _ = roc_curve(y_test, y_test_pred_proba_nr)
roc_auc_nr = auc(fpr_nr, tpr_nr)

fig = go.Figure()

# Add ROC curve
fig.add_trace(go.Scatter(
    x=fpr_with, y=tpr_with,
    mode='lines',
    name=f'XGBoost with RF-ELO (AUC = {roc_auc_with:.2f})',
    line=dict(color='darkorange', width=2)
))

fig.add_trace(go.Scatter(
    x=fpr_nr, y=tpr_nr,
    mode='lines',
    name=f'XGBoost Native (AUC = {roc_auc_nr:.2f})',
    line=dict(color='blue', width=2, dash='dash')
))

# Add diagonal line
fig.add_trace(go.Scatter(
    x=[0, 1], y=[0, 1],
    mode='lines',
    name='Uniform Classifier',
    line=dict(color='navy', width=2, dash='dash')
))

# Update layout
fig.update_layout(
    title='Receiver Operating Characteristic (ROC) Curve',
    xaxis_title='False Positive Rate',
    yaxis_title='True Positive Rate',
    xaxis=dict(range=[0.0, 1.0]),
    yaxis=dict(range=[0.0, 1.05]),
        legend=dict(
        # x=0.5,  # x position of the legend
        y=-0.3,  # y position of the legend
        xanchor='center',  # Anchor the x position to the center
        yanchor='top',     # Anchor the y position to the top
        orientation='h'    # Horizontal orientation
    ),
    height=500,
)


xgboost = model.named_steps['classifier']
importance = xgboost.feature_importances_
numeric_features= ['upid_rating', 'uuid_rating', 'rating_diff', 'level', 'user_grade']
categorical_features = ['difficulty']
feature_names = numeric_features+ list(model.named_steps['preprocessor'].transformers_[1][1].get_feature_names_out(categorical_features))
# new df for feature importance
feature_importance_df = pd.DataFrame({
    'Feature': feature_names,
    'Importance': importance
}).sort_values(by='Importance', ascending=False)

fig2 = go.Figure()

fig2.add_trace(go.Bar(
    x=feature_importance_df['Importance'],
    y=feature_importance_df['Feature'],
    orientation='h'
))

# Update layout
fig2.update_layout(
    title='Feature Importance for XGBoost with RF-ELO',
    xaxis_title='Feature Importance',
    yaxis_title='Feature',
    yaxis=dict(autorange='reversed'),  # Invert y-axis to match Matplotlib plot
    height=500,  # Set figure height
    width=800   # Set figure width
)


cm_nr = confusion_matrix(y_test, y_test_pred_nr)
fig3 = px.imshow(
    cm_nr,
    text_auto=True,
    color_continuous_scale='Blues',
    labels=dict(x='Predicted Labels', y='True Labels', color='Count'),
    title='Confusion Matrix XGBoost Native',
)

fig3.update_layout(
    xaxis_title='Predicted Labels',
    yaxis_title='True Labels',
    coloraxis_showscale=False
)

cm_with = confusion_matrix(y_test, y_test_pred_pkl)
# Plot confusion matrix with Plotly
fig4 = px.imshow(
    cm_with,
    text_auto=True,
    color_continuous_scale='Blues',
    labels=dict(x='Predicted Labels', y='True Labels', color='Count'),
    title='Confusion Matrix XGBoost with RF-ELO',
)

fig4.update_layout(
    xaxis_title='Predicted Labels',
    yaxis_title='True Labels',
    coloraxis_showscale=False
)


col1, col2 = st.columns(2)

with col1:
        st.plotly_chart(fig, width="stretch")
        st.plotly_chart(fig3, width="stretch")
with col2:
        st.plotly_chart(fig2, width="stretch")
        st.plotly_chart(fig4, width="stretch")



'''
### Monthly Model Monitoring
'''

df_metrics = load_train_performance()
accuracy_ = accuracy_score(y_test, y_test_pred_pkl)
precision_ = precision_score(y_test, y_test_pred_pkl)
recall_ = recall_score(y_test, y_test_pred_pkl)
f1_ = f1_score(y_test, y_test_pred_pkl)

df_metrics['Production: July 2019'] = [accuracy_, precision_, recall_, f1_, roc_auc_with]

st.table(df_metrics)
st.caption('Currently, for this proof-of-concept, Model Report is only for Arithmetic')