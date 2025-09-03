from django.shortcuts import render, redirect, get_object_or_404
from .models import Analysis
from .utils import analyze_documents
import warnings

# This is a good practice for beginners to avoid some common warnings
warnings.filterwarnings("ignore")

def home(request):
    """
    Handles the home page with the resume upload form.
    """
    if request.method == 'POST':
        resume_file = request.FILES.get('resume')
        job_desc = request.POST.get('job_description')

        if not resume_file or not job_desc:
            return render(request, 'resume_app/home.html', {'error_message': 'Please upload a file and enter a job description.'})

        # Save the uploaded files to the database
        analysis = Analysis.objects.create(
            resume=resume_file,
            job_description=job_desc
        )

        # Redirect the user to the results page with the ID of the new analysis
        return redirect('results', analysis_id=analysis.id)

    return render(request, 'resume_app/home.html')

def results(request, analysis_id):
    """
    Handles the results page, performs the analysis, and displays the output.
    """
    # Use get_object_or_404 to handle cases where the analysis_id doesn't exist
    analysis = get_object_or_404(Analysis, id=analysis_id)
    
    # This is the crucial step where you perform the analysis
    analysis_data = analyze_documents(analysis.resume, analysis.job_description)
    
    # Save the analysis data back to the model
    analysis.analysis_result = analysis_data
    analysis.save()
    
    context = {
        'analysis': analysis,
        'analysis_data': analysis_data
    }
    
    return render(request, 'resume_app/results.html', context)
