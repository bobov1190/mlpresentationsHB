from youtube_transcript_api import YouTubeTranscriptApi
api = YouTubeTranscriptApi()
for name, vid in [('ch5','wjZofJX0v4M'),('ch6','eMlx5fFNoYc'),('ch7','9-Jl0dxWQs8')]:
    try:
        t = api.fetch(vid, languages=['en'])
        lines = []
        for s in t:
            m = int(s.start//60); sec = int(s.start%60)
            lines.append(f"[{m:02d}:{sec:02d}] {s.text.replace(chr(10),' ')}")
        open(f'yt_{name}.txt','w',encoding='utf-8').write('\n'.join(lines))
        print(name, 'OK', len(lines))
    except Exception as e:
        print(name, 'ERR', type(e).__name__, str(e)[:200])
