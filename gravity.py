active = True

while active:
    print("\n======================================================")
    print("===         Welcome to Physics Encyclopedia!       ===")
    print("======================================================")
    print("Select a Physics Department:")
    print("1 - Mechanics and Dynamics (Formulas 1-9)")
    print("2 - Thermodynamics and Molecular Physics (Formulas 10-15)")
    print("3 - Electricity and Magnetism (Formulas 16-21)")
    print("4 - Optics and Waves (Formulas 22-26)")
    print("5 - Astrophysics and Cosmology (Formulas 27-31)")
    print("6 - Exit Program")
    print("======================================================")

    main_choice = input("Enter department number (1-6): ")

    g = 9.8
    G = 6.674e-11  # Gravitational constant
    c = 3e8        # Speed of light (m/s)

    # 1. Mechanics
    if main_choice == "1":
        print("\n--- Mechanics and Dynamics ---")
        print("1 - Distance Traveled (s = v * t)")
        print("2 - Free Fall Velocity (v = g * t)")
        print("3 - Acceleration (a = (v_f - v_i) / t)")
        print("4 - Newton's Second Law: Force (F = m * a)")
        print("5 - Kinetic Energy (E_k = m * v^2 / 2)")
        print("6 - Potential Energy (E_p = m * g * h)")
        print("7 - Momentum (p = m * v)")
        print("8 - Mechanical Work (A = F * s)")
        print("9 - Power (N = A / t)")
        
        sub_choice = input("Select a formula (1-9): ")
        
        if sub_choice == "1":
            v = float(input("Velocity (m/s): "))
            t = float(input("Time (seconds): "))
            print(f"-> Distance: {v * t} meters")
        elif sub_choice == "2":
            t = float(input("Time (seconds): "))
            print(f"-> Velocity: {g * t} m/s")
        elif sub_choice == "3":
            vi = float(input("Initial Velocity (m/s): "))
            vf = float(input("Final Velocity (m/s): "))
            t = float(input("Time (seconds): "))
            print(f"-> Acceleration: {(vf - vi) / t} m/s²")
        elif sub_choice == "4":
            m = float(input("Mass (kg): "))
            a = float(input("Acceleration (m/s²): "))
            print(f"-> Force: {m * a} Newtons (N)")
        elif sub_choice == "5":
            m = float(input("Mass (kg): "))
            v = float(input("Velocity (m/s): "))
            print(f"-> Kinetic Energy: {m * v * v / 2} Joules")
        elif sub_choice == "6":
            m = float(input("Mass (kg): "))
            h = float(input("Height (meters): "))
            print(f"-> Potential Energy: {m * g * h} Joules")
        elif sub_choice == "7":
            m = float(input("Mass (kg): "))
            v = float(input("Velocity (m/s): "))
            print(f"-> Momentum: {m * v} kg·m/s")
        elif sub_choice == "8":
            F = float(input("Force (N): "))
            s = float(input("Distance (meters): "))
            print(f"-> Work: {F * s} Joules")
        elif sub_choice == "9":
            A = float(input("Work (Joules): "))
            t = float(input("Time (seconds): "))
            print(f"-> Power: {A / t} Watts (W)")

    # 2. Thermodynamics
    elif main_choice == "2":
        print("\n--- Thermodynamics and Molecular Physics ---")
        print("10 - Density (ρ = m / V)")
        print("11 - Heat Absorbed/Released (Q = c * m * Δt)")
        print("12 - Heat of Fusion (Q = λ * m)")
        print("13 - Heat of Vaporization (Q = L * m)")
        print("14 - Ideal Gas Pressure (P = n * k * T)")
        print("15 - Heat Engine Efficiency (η = (Q_1 - Q_2) / Q_1)")
        
        sub_choice = input("Select a formula (10-15): ")
        
        if sub_choice == "10":
            m = float(input("Mass (kg): "))
            V = float(input("Volume (m³): "))
            print(f"-> Density: {m / V} kg/m³")
        elif sub_choice == "11":
            c_sp = float(input("Specific Heat Capacity (J/kg·°C): "))
            m = float(input("Mass (kg): "))
            dt = float(input("Temperature Change (Δt): "))
            print(f"-> Heat Quantity: {c_sp * m * dt} Joules")
        elif sub_choice == "12":
            lam = float(input("Specific Heat of Fusion (J/kg): "))
            m = float(input("Mass (kg): "))
            print(f"-> Heat of Fusion: {lam * m} Joules")
        elif sub_choice == "13":
            L = float(input("Specific Heat of Vaporization (J/kg): "))
            m = float(input("Mass (kg): "))
            print(f"-> Required Heat: {L * m} Joules")
        elif sub_choice == "14":
            n = float(input("Concentration (1/m³): "))
            T = float(input("Temperature (Kelvin): "))
            k = 1.38e-23
            print(f"-> Pressure: {n * k * T} Pascals (Pa)")
        elif sub_choice == "15":
            q1 = float(input("Heat from Source (J): "))
            q2 = float(input("Heat to Sink (J): "))
            eta = ((q1 - q2) / q1) * 100
            print(f"-> Efficiency: {eta}%")

    # 3. Electricity
    elif main_choice == "3":
        print("\n--- Electricity and Magnetism ---")
        print("16 - Ohm's Law (I = U / R)")
        print("17 - Electrical Resistance (R = ρ * l / S)")
        print("18 - Electrical Work (A = I * U * t)")
        print("19 - Joule's Law (Q = I^2 * R * t)")
        print("20 - Capacitance (C = q / U)")
        print("21 - Magnetic Flux (Φ = B * S)")
        
        sub_choice = input("Select a formula (16-21): ")
        
        if sub_choice == "16":
            U = float(input("Voltage (Volts): "))
            R = float(input("Resistance (Ohms): "))
            print(f"-> Current: {U / R} Amperes (A)")
        elif sub_choice == "17":
            rho = float(input("Resistivity (Ohm·m): "))
            l = float(input("Wire Length (meters): "))
            S = float(input("Cross-sectional Area (mm²): "))
            print(f"-> Resistance: {rho * l / S} Ohms")
        elif sub_choice == "18":
            I = float(input("Current (A): "))
            U = float(input("Voltage (V): "))
            t = float(input("Time (seconds): "))
            print(f"-> Electrical Work: {I * U * t} Joules")
        elif sub_choice == "19":
            I = float(input("Current (A): "))
            R = float(input("Resistance (Ohms): "))
            t = float(input("Time (seconds): "))
            print(f"-> Heat Generated: {I * I * R * t} Joules")
        elif sub_choice == "20":
            q = float(input("Charge (Coulombs): "))
            U = float(input("Voltage (Volts): "))
            print(f"-> Capacitance: {q / U} Farads (F)")
        elif sub_choice == "21":
            B = float(input("Magnetic Induction (Tesla): "))
            S = float(input("Area (m²): "))
            print(f"-> Magnetic Flux: {B * S} Webers (Wb)")

    # 4. Optics and Waves
    elif main_choice == "4":
        print("\n--- Optics and Waves ---")
        print("22 - Wavelength (λ = v / ν)")
        print("23 - Wave Period (T = 1 / ν)")
        print("24 - Refractive Index (n = c / v)")
        print("25 - Optical Power of a Lens (D = 1 / F)")
        print("26 - Photon Energy (E = h * ν)")
        
        sub_choice = input("Select a formula (22-26): ")
        
        if sub_choice == "22":
            v = float(input("Wave Speed (m/s): "))
            nu = float(input("Frequency (Hz): "))
            print(f"-> Wavelength: {v / nu} meters")
        elif sub_choice == "23":
            nu = float(input("Frequency (Hz): "))
            print(f"-> Period: {1 / nu} seconds")
        elif sub_choice == "24":
            v = float(input("Speed of Light in Medium (m/s): "))
            print(f"-> Refractive Index: {c / v}")
        elif sub_choice == "25":
            F = float(input("Focal Length (meters): "))
            print(f"-> Optical Power: {1 / F} Diopters (dpt)")
        elif sub_choice == "26":
            nu = float(input("Frequency (Hz): "))
            h = 6.626e-34  # Planck's constant
            print(f"-> Photon Energy: {h * nu} Joules")

    # 5. Astrophysics
    elif main_choice == "5":
        print("\n--- Astrophysics and Cosmology ---")
        print("27 - Law of Universal Gravitation (F = G * M_1 * M_2 / r^2)")
        print("28 - First Cosmic Velocity (v_1 = √(G * M / R))")
        print("29 - Second Cosmic Velocity / Escape Velocity (v_2 = √(2 * G * M / R))")
        print("30 - Schwarzschild Radius / Event Horizon (R_s = 2 * G * M / c^2)")
        print("31 - Mass-Energy Equivalence (E = m * c^2)")
        
        sub_choice = input("Select a formula (27-31): ")
        
        if sub_choice == "27":
            m1 = float(input("Mass of first body (kg): "))
            m2 = float(input("Mass of second body (kg): "))
            r = float(input("Distance between them (meters): "))
            F_grav = (G * m1 * m2) / (r * r)
            print(f"-> Gravitational Force: {F_grav} Newtons (N)")
        elif sub_choice == "28":
            M = float(input("Mass of planet/star (kg): "))
            R = float(input("Radius of planet (meters): "))
            v1 = (G * M / R) ** 0.5
            print(f"-> First Cosmic Velocity: {v1} m/s")
        elif sub_choice == "29":
            M = float(input("Mass of planet/star (kg): "))
            R = float(input("Radius of planet (meters): "))
            v2 = (2 * G * M / R) ** 0.5
            print(f"-> Escape Velocity: {v2} m/s")
        elif sub_choice == "30":
            M = float(input("Mass of Black Hole (kg): "))
            Rs = (2 * G * M) / (c * c)
            print(f"-> Event Horizon Radius (Rs): {Rs} meters")
        elif sub_choice == "31":
            m_mass = float(input("Mass (kg): "))
            E_total = m_mass * c * c
            print(f"-> Total Energy (E): {E_total} Joules")

    # 6. Exit
    elif main_choice == "6":
        print("\nYou have successfully closed Physics Encyclopedia. Good luck! 🌌")
        active = False

    else:
        print("\nInvalid choice! Please select a main menu number (1-6).")