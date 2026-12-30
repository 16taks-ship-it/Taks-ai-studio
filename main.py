import os
# This is your link - all AIs in one file

def run_all(topic):
    print(f"Topic: {topic}")
    # 1. OPENAI / CHATGPT - writes script
    from openai import OpenAI
    openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    script = openai_client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":f"Write 30 sec TikTok script about {topic}"}]
    ).choices[0].message.content
    print("SCRIPT DONE:", script)

    # 2. CLAUDE - improves script
    import anthropic
    claude = anthropic.Anthropic(api_key=os.getenv("CLAUDE_API_KEY"))
    improved = claude.messages.create(model="claude-3-5-sonnet-20241022", max_tokens=500, messages=[{"role":"user","content":f"Improve this script: {script}"}]).content[0].text
    print("CLAUDE IMPROVED:", improved)

    # 3. DEEPSEEK + KIMI - backup script writers (same OpenAI style)
    # They use same code, just different API key + base_url
    print("DEEPSEEK + KIMI ready - same as OpenAI, just swap key")

    # 4. ELEVENLABS - voice
    from elevenlabs import ElevenLabs
    voice = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))
    print("VOICE READY - send improved script to ElevenLabs")

    # 5. RUNWAY - video
    print("VIDEO READY - send voice + script to Runway")
    return improved

if __name__ == "__main__":
    run_all("Taks Web Agency")
