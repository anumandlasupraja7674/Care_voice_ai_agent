# Appointment booking logic

# Simple database
DOCTORS = {
    "dr_armaan": {"name": "Dr. Armaan", "specialty": "Cardiologist"},
    "dr_kumar": {"name": "Dr. Kumar", "specialty": "Dentist"}
}

SLOTS = {
    "dr_armaan": ["09:00", "10:00", "10:30", "14:00", "14:30", "16:00"],
    "dr_kumar": ["09:00", "11:00", "15:00", "16:00"]
}

def get_available_slots(doctor_id: str = "dr_armaan"):
    """Get available slots for a doctor"""
    return SLOTS.get(doctor_id, [])

def book_appointment(patient_id: str, doctor_id: str, time_slot: str):
    """Book an appointment"""
    available = SLOTS.get(doctor_id, [])
    
    if time_slot in available:
        return {
            "status": "confirmed",
            "message": f"Your appointment is confirmed with {DOCTORS[doctor_id]['name']} at {time_slot}",
            "doctor": doctor_id,
            "time": time_slot
        }
    else:
        return {
            "status": "failed",
            "message": f"Sorry, {time_slot} is not available. Try: {', '.join(available)}",
            "available": available
        }