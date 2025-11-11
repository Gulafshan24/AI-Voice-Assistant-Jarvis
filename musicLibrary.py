music_links = {
    "stealth": "https://youtu.be/U47Tr9BB_wE?si=8OZ_aDTl82Z0Ags4",
    "jhol": "https://youtu.be/-2RAq5o5pwc?si=3KvUU26aYB3dH6rE",
    "idedo": "https://youtu.be/VQ2-HPwxAZY?si=lZzf6mEIcV_IAKy0",
    "ishq": "https://youtu.be/rnyrDk4G68g?si=2tzxhJNUG2ZblOlC",
    "reason": "https://youtu.be/-YlmnPh-6rE?si=hfvzs_bQNGn9AfqY",
    "bottle":"https://open.spotify.com/track/4POUtQVIh3z5V1RmJfxPDk?si=2cb73714ce434235s",
    "chocolate":"https://open.spotify.com/track/7eTIs4iPvHTaf5KHXw4SOv?si=96f74d3c3d6c4975"
}

def music(song):
    song = song.lower().strip()
    return music_links.get(song)
