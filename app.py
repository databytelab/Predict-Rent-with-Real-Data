import gradio as gr
import joblib
import numpy as np

# Load model
model = joblib.load("rent_predictor.joblib")

# Prediction logic
def predict_rent(area, location_label):
    location_map = {"Average (1)": 1, "Good (2)": 2, "Excellent (3)": 3}
    location = location_map[location_label]
    X_new = np.array([[area, location]])
    rent_pred = model.predict(X_new)[0]
    return f"🏠 Predicted Rent: €{rent_pred:.2f}"
# Header & Footer
header_html = """
<div style='background: linear-gradient(90deg, #3498db, #2ecc71); padding: 20px; text-align: center; color: white; border-radius: 8px;'>
  
  <h1 style='margin: 0; font-size: 2.5em;'>🏡 Apartment Rent Prediction</h1>
  
  <p style='font-size: 1.2em;'>Enter area & select location to predict rent instantly</p>
</div>
"""

footer_html = """
<div style='text-align:center; color:#95a5a6; font-size: 0.9em; margin-top: 20px;'>
  Made with ❤️ using <b>Machine Learning</b> & <b>Gradio</b>
</div>
"""

icon_html = """
<div style='text-align:center;'>
  <img src='https://cdn-icons-png.flaticon.com/512/1946/1946436.png' width='150' />
</div>
"""

with gr.Blocks(theme=gr.themes.Soft()) as demo:
    # Header banner
    gr.HTML(header_html)

    # Inputs section
    with gr.Row():
        with gr.Column(scale=1):
            gr.HTML(icon_html)  # Add home icon
        with gr.Column(scale=3):
            #Add option for area entry
            area_input = gr.Number(label="📐 Enter Area (sqm)", value=50, interactive=True)
            #Add drop down menue for location
            location_input = gr.Dropdown(
                ["Average (1)", "Good (2)", "Excellent (3)"],
                label="📍 Select Location",
                interactive=True
            )
            #Add button for prediction
            predict_btn = gr.Button("🚀 Predict Rent")

    # Output section
    output = gr.Textbox(label="✨ Prediction", placeholder="Prediction will appear here", interactive=False)

    # Footer
    gr.HTML(footer_html)

    predict_btn.click(fn=predict_rent, inputs=[area_input, location_input], outputs=output)
demo.launch()




# import gradio as gr
# import joblib
# import numpy as np

# model = joblib.load("rent_predictor.joblib")

# def predict_rent(area, location_label):
#     location_map = {"Average (1)": 1, "Good (2)": 2, "Excellent (3)": 3}
#     location = location_map[location_label]
#     X_new = np.array([[area, location]])
#     rent_pred = model.predict(X_new)[0]
#     return f"Predicted Rent: €{rent_pred:.2f}"

# title = "<h1 style='text-align: center; color: #2c3e50;'>🏠 Welcome to <span style='color:#3498db;'>APARTMENT RENT PREDICTION</span></h1>"

# with gr.Blocks(theme=gr.themes.Soft()) as demo:
#     gr.HTML(title)

#     with gr.Row():
#         area_input = gr.Number(label="Enter Area (sqm)", value=50)
#         location_input = gr.Dropdown(
#             ["Average (1)", "Good (2)", "Excellent (3)"],
#             label="Select Location"
#         )
#     with gr.Row():
#         predict_btn = gr.Button("Predict Rent")

#     output = gr.Textbox(label="Prediction")

#     predict_btn.click(fn=predict_rent, inputs=[area_input, location_input], outputs=output)

# demo.launch()
