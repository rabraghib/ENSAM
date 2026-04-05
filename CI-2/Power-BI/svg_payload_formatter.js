// Node-RED function to format the payload for ui_svg_graphics
const payload = msg.payload;
const commands = [];

// Mapping of total available dots per zone from the generated SVG template
const zoneDots = { zone1: 120, zone2: 386, zone3: 61, zone4: 418 };
const attendance = payload.attendance;
const lighting = payload.lighting;

// Calculate global attendance dynamically
let globalCurrent = 0;
let globalCapacity = attendance.globalCapacity || 20000;

['zone1', 'zone2', 'zone3', 'zone4'].forEach((zone) => {
    const data = attendance[zone];
    if (data) {
        globalCurrent += data.current || 0;
        
        // --- 1. Attendance Dots Illustration ---
        const capacity = data.capacity || 1;
        const current = data.current || 0;
        const totalDots = zoneDots[zone];
        
        // Calculate proportion of dots to turn 'active'
        const percentage = Math.min(1, Math.max(0, current / capacity));
        const activeDots = Math.round(percentage * totalDots);
        
        // Reset all dots in this zone to 'muted' state (e.g. low opacity)
        commands.push({
            command: "update_style",
            selector: `#${zone}_dots path`,
            style: { "opacity": "0.15", "fill": "#A0A0A0" }
        });
        
        // Set 'active' state for the corresponding proportion of dots
        if (activeDots > 0) {
            commands.push({
                command: "update_style",
                // Nth-child trick allows selecting exactly N items in SVG visually!
                selector: `#${zone}_dots path:nth-child(-n+${activeDots})`,
                style: { "opacity": "1.0", "fill": "#FF3333" } // Customize active color here
            });
        }
        
        // --- 2. Lighting Illustration ---
        // Uses CSS brightness filter on the background groups
        const lightValue = lighting[zone] !== undefined ? lighting[zone] : 100;
        // 100 = full visibility, 0 = black/dark
        commands.push({
            command: "update_style",
            selector: `#${zone}_bg`,
            style: { "filter": `brightness(${lightValue}%)` }
        });
    }
});

// If the payload provides a specific global value, we use it, otherwise use the sum
globalCurrent = attendance.global > 0 ? attendance.global : globalCurrent;

// --- 3. Global Attendance Illustration ---
commands.push({
    command: "update_text",
    selector: "#global_attendance",
    textContent: `${globalCurrent} / ${globalCapacity}`
});

// Return the fully formatted output commands to the ui_svg_graphics node
msg.payload = commands;
return msg;
