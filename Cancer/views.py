from django.http import HttpResponse
from django.shortcuts import render 
from django.conf import settings
import pickle
import os

model_path = os.path.join(settings.BASE_DIR, "model.pkl")
with open(model_path, "rb") as file:
    model = pickle.load(file)

def home(request):
    return HttpResponse("Home Page - Euphoria GenX")

def about(request):
    return HttpResponse("About Page - Euphoria GenX")

def contact(request):
    return HttpResponse("Contact Page - Euphoria GenX")

def base(request):
    if request.method == "POST":
        radius_mean = float(request.POST['radius_mean'])
        texture_mean = float(request.POST['texture_mean'])
        perimeter_mean = float(request.POST['perimeter_mean'])
        area_mean = float(request.POST['area_mean'])
        smoothness_mean = float(request.POST['smoothness_mean'])
        compactness_mean = float(request.POST['compactness_mean'])
        concavity_mean = float(request.POST['concavity_mean'])
        concave_points_mean = float(request.POST['concave_points_mean'])
        symmetry_mean = float(request.POST['symmetry_mean'])
        fractal_dimension_mean = float(request.POST['fractal_dimension_mean'])
        
        radius_se = float(request.POST['radius_se'])
        texture_se = float(request.POST['texture_se'])
        perimeter_se = float(request.POST['perimeter_se'])
        area_se = float(request.POST['area_se'])
        smoothness_se = float(request.POST['smoothness_se'])
        compactness_se = float(request.POST['compactness_se'])
        concavity_se = float(request.POST['concavity_se'])
        concave_points_se = float(request.POST['concave_points_se'])
        symmetry_se = float(request.POST['symmetry_se'])
        fractal_dimension_se = float(request.POST['fractal_dimension_se'])
        
        radius_worst = float(request.POST['radius_worst'])
        texture_worst = float(request.POST['texture_worst'])
        perimeter_worst = float(request.POST['perimeter_worst'])
        area_worst = float(request.POST['area_worst'])
        smoothness_worst = float(request.POST['smoothness_worst'])
        compactness_worst = float(request.POST['compactness_worst'])
        concavity_worst = float(request.POST['concavity_worst'])
        concave_points_worst = float(request.POST['concave_points_worst'])
        symmetry_worst = float(request.POST['symmetry_worst'])
        fractal_dimension_worst = float(request.POST['fractal_dimension_worst'])

        data = [[radius_mean,texture_mean,perimeter_mean,area_mean,smoothness_mean,compactness_mean, concavity_mean,concave_points_mean,symmetry_mean,fractal_dimension_mean, radius_se,texture_se,perimeter_se,area_se,smoothness_se,compactness_se, concavity_se,concave_points_se,symmetry_se,fractal_dimension_se, radius_worst,texture_worst,perimeter_worst,area_worst,smoothness_worst,compactness_worst, concavity_worst,concave_points_worst,symmetry_worst,fractal_dimension_worst ]]
        print(model.predict(data))

    return render(request, "Index.html")