from celery_config import app

@app.task
def process_video(video_id):
    print(f"Processing video with ID: {video_id}")
    return f"Video {video_id} processed successfully."