from django.contrib import admin
from .models import Doctor, Patient, PatientDoctorMapping

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'specialization', 'phone', 'created_at')
    search_fields = ('name', 'email', 'specialization')
    list_filter = ('specialization', 'created_at')

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'gender', 'phone', 'created_by', 'created_at')
    search_fields = ('name', 'phone')
    list_filter = ('gender', 'created_at')
    raw_id_fields = ('created_by',)
    
    def get_readonly_fields(self, request, obj=None):
        if obj:  # Editing existing patient
            return ('created_by',)
        return ()
    
    def save_model(self, request, obj, form, change):
        if not change:  # Creating new patient
            obj.created_by = request.user
        super().save_model(request, obj, form, change)

@admin.register(PatientDoctorMapping)
class PatientDoctorMappingAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'assigned_by', 'assigned_at')
    search_fields = ('patient__name', 'doctor__name')
    list_filter = ('assigned_at',)
    raw_id_fields = ('patient', 'doctor', 'assigned_by')
