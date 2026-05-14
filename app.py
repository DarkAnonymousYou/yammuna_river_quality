import numpy as np
from flask import Flask,request,jsonify,render_template
import pickle
import pandas as pd
# from sklearn.metrics import PredictionErrorDisplay

app=Flask(__name__)
model=pickle.load(open('final_model1.pkl','rb'))
@app.route('/')
def view():
   return render_template('index.html')

@app.route('/home')
def home():
   return render_template('index.html')

@app.route('/predict',methods=['POST'])
def predict():
    data1=int(request.form["place"])
    data2=float(request.form["ph"])
    data3=float(request.form["do"])
    data4=float(request.form["bod"])
    data5=float(request.form["cod"])
    data6=float(request.form["tc"])
    data7=float(request.form["fc"])
    arr=np.array([[data1,data2, data3,data4,data5,data6,data7]])
    output=model.predict(arr)
    print(output)
    if output==[1]:
      result="Drinking water source without conventional treatment but after disinfection"
    elif output==[2]:
       result="Outdoor bathing (organised)"
    elif output==[3]:
       result="Drinking water source after conventional treatment and disinfection"
    elif output==[4]:
       result="Propagation of wild life and fisheries"
    elif output==[5]:
       result="Irrigation, Industrial cooling, controlled waste disposal"
    else:
       result="You Entered Wrong Input"
    return jsonify({'result': result})

if __name__=='__main__':
   app.run(debug=True)