from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

# Simple Python lists to store gigs and applications while the program runs
gigs = [
    {
        "title": "Python Lab Record Formatting",
        "employer": "CSE Senior",
        "pay": "Rs. 300",
        "time": "Weekend (3 Hours)",
        "details": "Format 15 Python programs with neat output screenshots."
    },
    {
        "title": "Evening Bookstore Helper",
        "employer": "Sri Balaji Book Shop",
        "pay": "Rs. 250 / day",
        "time": "6:30 PM - 8:30 PM",
        "details": "Help arrange engineering books and manage evening rush."
    }
]

applications = []


class SimpleGigServer(BaseHTTPRequestHandler):
    def do_GET(self):
        gig_cards = ""
        for g in gigs:
            gig_cards += f"""
            <div style="border:1px solid #ccc; padding:12px; margin-bottom:10px; border-radius:6px; background:#fff;">
                <b>{g['title']}</b> - <span style="color:green;"><b>{g['pay']}</b></span><br>
                <small>Posted by: {g['employer']} | Time: {g['time']}</small>
                <p>{g['details']}</p>
            </div>
            """

        app_list = ""
        for a in applications:
            app_list += f"<li><b>{a['name']}</b> ({a['phone']}) applied for <b>{a['gig']}</b></li>"
        if not app_list:
            app_list = "<li>No applications yet.</li>"

        html = f"""
        <html>
        <head><title>CampusEarn - Student Part-Time Portal</title></head>
        <body style="font-family: Arial; max-width: 800px; margin: 20px auto; background:#f5f5f5; padding:15px;">
            <h2>CampusEarn - Part-Time Work for Students</h2>
            <p>Find short tasks to earn money for stationery, travel, and exam fees.</p>
            <hr>

            <h3>Available Part-Time Gigs</h3>
            {gig_cards}

            <div style="display:flex; gap:20px; margin-top:20px;">
                <div style="flex:1; background:#fff; padding:15px; border:1px solid #ccc; border-radius:6px;">
                    <h3>Post a New Gig</h3>
                    <form method="POST" action="/add_gig">
                        Title:<br><input type="text" name="title" required style="width:100%; margin-bottom:8px;"><br>
                        Shop / Club Name:<br><input type="text" name="employer" required style="width:100%; margin-bottom:8px;"><br>
                        Pay (Rs.):<br><input type="text" name="pay" required style="width:100%; margin-bottom:8px;"><br>
                        Time:<br><input type="text" name="time" required style="width:100%; margin-bottom:8px;"><br>
                        Details:<br><input type="text" name="details" required style="width:100%; margin-bottom:10px;"><br>
                        <button type="submit">Post Gig</button>
                    </form>
                </div>

                <div style="flex:1; background:#fff; padding:15px; border:1px solid #ccc; border-radius:6px;">
                    <h3>Apply for a Gig</h3>
                    <form method="POST" action="/apply">
                        Your Name:<br><input type="text" name="name" required style="width:100%; margin-bottom:8px;"><br>
                        Gig Title:<br><input type="text" name="gig" required style="width:100%; margin-bottom:8px;"><br>
                        Phone Number:<br><input type="text" name="phone" required style="width:100%; margin-bottom:10px;"><br>
                        <button type="submit">Apply Now</button>
                    </form>
                </div>
            </div>

            <h3>Recent Applications</h3>
            <ul>{app_list}</ul>
        </body>
        </html>
        """

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))

    def do_POST(self):
        length = int(self.headers["Content-Length"])
        raw_data = self.rfile.read(length).decode("utf-8")
        form = parse_qs(raw_data)

        if self.path == "/add_gig":
            gigs.append({
                "title": form.get("title", [""])[0],
                "employer": form.get("employer", [""])[0],
                "pay": form.get("pay", [""])[0],
                "time": form.get("time", [""])[0],
                "details": form.get("details", [""])[0]
            })
        elif self.path == "/apply":
            applications.append({
                "name": form.get("name", [""])[0],
                "gig": form.get("gig", [""])[0],
                "phone": form.get("phone", [""])[0]
            })

        self.send_response(303)
        self.send_header("Location", "/")
        self.end_headers()


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), SimpleGigServer)
    print("Running on http://localhost:8000")
    server.serve_forever()