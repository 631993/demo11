
#Learning has no end 

def learning_stage(stage):
    stages = {
        "beginner": "You are just starting out. Focus on the basics and build a strong foundation.",
        "intermediate": "You have some experience. Keep practicing and start exploring more complex concepts.",
        "advanced": "You are proficient. Challenge yourself with difficult problems and refine your skills.",
        "expert": "You have mastered the subject. Share your knowledge and mentor others."
    }
    
    return stages.get(stage.lower(), "Unknown stage. Please choose from: beginner, intermediate, advanced, expert.")

# Example usage:
print(learning_stage("beginner"))
print(learning_stage("expert"))
print(learning_stage("novice"))