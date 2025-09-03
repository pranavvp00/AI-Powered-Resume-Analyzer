from django.db import models

class Analysis(models.Model):
    # This field will store the uploaded resume file.
    # The 'upload_to' argument tells Django to save it in a 'resumes/' subdirectory
    # within the 'MEDIA_ROOT' you defined in settings.py.
    resume = models.FileField(upload_to='resumes/')
    
    # This field stores the text of the job description.
    job_description = models.TextField()
    
    # This field will store the results of your analysis. 
    # JSONField is great for storing structured data like Python dictionaries.
    # `null=True` and `blank=True` mean this field is optional when saving.
    analysis_result = models.JSONField(null=True, blank=True)
    
    # `auto_now_add=True` automatically sets the timestamp when the object is created.
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Analysis for {self.resume.name} on {self.uploaded_at.strftime('%Y-%m-%d')}"
