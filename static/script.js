async function fetchEvents() {
    const container = document.getElementById("events-container");

  
    container.innerHTML = `
        <div class="loading">
            Fetching latest activity...
        </div>
    `;

    try {
        const response = await fetch("https://tunnel-3ea2d2a4.port-key.dev/webhook/events");

        if (!response.ok) {
            throw new Error("Network response was not ok");
        }

        const events = await response.json();
        console.log("Fetched Events:", events);

        container.innerHTML = "";

        if (!Array.isArray(events) || events.length === 0) {
            container.innerHTML = `
                <div class="loading">
                    No repository activity yet.
                </div>
            `;
            return;
        }

        events.forEach((event, index) => {
            const card = document.createElement("div");
            card.classList.add("event-card");

       
            const actionType = event.action_type || event.action || "push";
            card.classList.add(actionType);

        
            const shortHash = event.request_id
                ? event.request_id.substring(0, 7)
                : "";

           
            const formattedTime = event.timestamp
                ? new Date(event.timestamp).toLocaleString()
                : "Unknown time";

            let title = "";

            if (actionType === "push") {
                title = `${event.author} pushed to ${event.to_branch}`;
            } else if (actionType === "pull_request") {
                title = `${event.author} submitted a pull request from ${event.from_branch} to ${event.to_branch}`;
            } else if (actionType === "merge") {
                title = `${event.author} merged ${event.from_branch} into ${event.to_branch}`;
            } else {
                title = `${event.author} performed ${actionType}`;
            }

            card.innerHTML = `
                <div class="event-title">${title}</div>
                <div class="meta">
                    ${shortHash ? `<span class="hash">${shortHash}</span>` : ""}
                    ${formattedTime}
                </div>
            `;

            
            card.style.opacity = 0;
             card.onclick = () => {
        if (event.request_id) {
            const url = `https://github.com/Asmit13/action-repo/commit/${event.request_id}`;
            window.open(url, "_blank");
        }
    };
            container.appendChild(card);

            setTimeout(() => {
                card.style.transition = "opacity 0.4s ease";
                card.style.opacity = 1;
            }, 100 * index);
        });

    } catch (error) {
        console.error("Error fetching events:", error);

        container.innerHTML = `
            <div class="loading" style="color: #e74c3c;">
                Unable to fetch events. Please try again.
            </div>
        `;
    }
}


fetchEvents();


setInterval(fetchEvents, 15000);