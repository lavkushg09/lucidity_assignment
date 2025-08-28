# Delivery Route Optimizer

This project simulates a delivery executive  who needs to deliver multiple orders in the **shortest possible time**.    

Travel times are estimated using the **haversine formula** with an average speed of **20 km/h** (ignoring real road distances and traffic delays).  

---

## 📂 Features
- Input: Locations (`lat, lon`) for delivery executive, restaurants, and consumers.  
- Supports **waiting times** (restaurant preparation time).  
- Finds the **optimal route** to complete all deliveries.  
  

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/lavkushg09/lucidity_assignment.git
cd lucidity_assignment
```




Run the program:

```bash
python main.py
```

---

## 🧪 Testing with Different Scenarios

The **default scenario** is already defined in `main.py`.  
If you want to check other scenarios (for example, new restaurant/consumer locations or preparation times), you can **change the input directly in `main.py`**:

- Update the **locations** dictionary (latitude/longitude for Aman, R1, R2, C1, C2).  
- Update the **waiting times** dictionary.  

Then re-run:

```bash
python main.py
```

This will simulate the new scenario and give you the optimized delivery route and total time.

