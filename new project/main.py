class ExpertSystem:
    def __init__(self):
        # Facts are stored as a set for quick lookups and uniqueness
        self.initial_facts = set()  # Store facts added by user/initial setup
        self.inferred_facts = set() # Store facts derived by the system
        self.rules = []
        self.inference_log = []

    def add_fact(self, fact):
        """Adds an initial fact (symptom) to the system."""
        self.initial_facts.add(fact)

    def add_rule(self, conditions, conclusion):
        """Adds a rule to the system."""
        self.rules.append({
            'conditions': set(conditions),
            'conclusion': conclusion
        })

    def get_all_facts(self):
        """Returns the combined set of all known facts."""
        return self.initial_facts.union(self.inferred_facts)

    def run_forward_chaining(self, max_iterations=100):
        """
        Infers new facts using forward chaining until no new facts are found.
        """
        print("--- Starting Forward Chaining Inference ---")
        
        new_facts_added = True
        iteration = 0
        
        while new_facts_added and iteration < max_iterations:
            new_facts_added = False
            iteration += 1
            current_facts = self.get_all_facts()
            
            # List to store conclusions *newly* found in the current pass
            conclusions_this_pass = []
            
            print(f"\n**Iteration {iteration}:** Checking rules...")

            for rule_index, rule in enumerate(self.rules):
                conditions = rule['conditions']
                conclusion = rule['conclusion']
                
                # Check 1: Are ALL conditions met by the current set of facts?
                # Check 2: Has the conclusion NOT already been inferred?
                if conditions.issubset(current_facts) and conclusion not in self.get_all_facts():
                    
                    conclusions_this_pass.append(conclusion)
                    
                    # Log the inference step for the reasoning path
                    log_entry = (
                        f"Rule R{rule_index + 1} Fired (IF {', '.join(conditions)} THEN **{conclusion}**)"
                    )
                    self.inference_log.append(log_entry)

            # Add all new conclusions found in this pass to the inferred facts base
            for fact_to_add in conclusions_this_pass:
                if fact_to_add not in self.inferred_facts:
                    self.inferred_facts.add(fact_to_add)
                    new_facts_added = True
                    print(f"-> NEW FACT INFERRED: **{fact_to_add}**")

        print("\n--- Inference Complete ---")
        if iteration >= max_iterations:
             print(f"Warning: Reached max iterations ({max_iterations}). Inference may be incomplete.")

    def display_results(self):
        """Displays the final set of inferred facts and the reasoning path."""
        
        print("\n" + "="*50)
        print("## ✅ Final Conclusions and Facts Base")
        print("="*50)
        print(f"**Initial User Facts (Symptoms):** {sorted(list(self.initial_facts))}")
        print(f"**Inferred Facts (Conclusions):** {sorted(list(self.inferred_facts))}")
        
        print("\n" + "-"*50)
        print("## 👣 Reasoning Path (Inference Steps)")
        print("-"*50)
        if self.inference_log:
            # We use an index for the log to show the order of firing
            for i, step in enumerate(self.inference_log):
                print(f"{i+1}. {step}")
        else:
            print("* No rules were fired.")

# --- Example Usage: Simple Medical/Diagnosis System ---

def setup_system():
    # 1. Initialize the Expert System
    system = ExpertSystem()
    
    # 2. Build the Rules Base (Multi-step inference is supported)
    # R1: IF fever AND cough THEN has_cold
    system.add_rule(conditions=['fever', 'cough'], conclusion='has_cold') 
    
    # R2: IF high_temp AND chills THEN has_fever (This fact 'fever' chains to R1)
    system.add_rule(conditions=['high_temp', 'chills'], conclusion='fever') 
    
    # R3: IF has_cold AND sore_throat THEN needs_rest (This uses an inferred fact 'has_cold')
    system.add_rule(conditions=['has_cold', 'sore_throat'], conclusion='needs_rest')
    
    # R4: IF needs_rest AND has_cold THEN take_medicine
    system.add_rule(conditions=['needs_rest', 'has_cold'], conclusion='take_medicine')

    # R5: IF stomach_ache THEN check_diet
    system.add_rule(conditions=['stomach_ache'], conclusion='check_diet')
    
    return system

# Setup the system
expert_system = setup_system()

print("Initial facts base is empty. Let's add user symptoms.")

# Example: Add user-provided facts/symptoms
user_symptoms = ['high_temp', 'chills', 'cough', 'sore_throat', 'stomach_ache']
print(f"**User Symptoms Entered:** {user_symptoms}")

for symptom in user_symptoms:
    expert_system.add_fact(symptom)

# 4. Run the Rule Engine
expert_system.run_forward_chaining()

# 5. Display the Results and Reasoning Path
expert_system.display_results()