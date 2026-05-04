    # Lawyer Game Rewrite
# Narrative courtroom career game

player_name = ""
rival_name = "Adrian Cross"

chapter = 1
career_score = 0
reputation = 0
morality = 0
money = 500
bad_cases = 0
rival_score = 0
rival_trust = 5
rival_suspicion = 0
game_over = False

case_history = []

witness_kidnapped = False
met_witness = False


def intro():
    global player_name

    print("==============================")
    print("COURTROOM: DEFENSE ATTORNEY")
    print("==============================")
    print("You are a new defense attorney trying to build a legal career.")
    print("Every case matters. Every choice follows you.\n")

    player_name = input("Enter your lawyer name: ")


def law_school_flashback():
    global rival_trust, rival_suspicion

    print("\n==============================")
    print("FLASHBACK: LAW SCHOOL")
    print("==============================")

    print(f"You remember your final year of law school with {rival_name}.")
    print("You studied together, argued mock trials together, and promised you would both make it.")
    print(f"One night, {rival_name} pulled you aside after class.\n")

    print(f'{rival_name}: "We should start a firm together after graduation."')
    print(f'{rival_name}: "You and me. Defense, civil rights, real cases. We could build something."')

    print("\nBut you had already accepted a job offer from a respected defense firm.")

    print("\nWhat did you say?")
    print("1. Turn him down honestly")
    print("2. Tell him you might think about it")
    print("3. Say nothing and avoid the conversation")

    choice = input("> ")

    if choice == "1":
        print(f'\nYou: "Adrian... I already accepted another job."')
        print(f'{rival_name} smiles, but it does not reach his eyes.')
        print(f'{rival_name}: "Yeah. Of course you did."')
        rival_trust -= 1

    elif choice == "2":
        print(f'\nYou: "Let me think about it."')
        print("You both know you are not really going to say yes.")
        print(f'{rival_name}: "Sure. Take your time."')
        rival_trust -= 2
        rival_suspicion += 1

    elif choice == "3":
        print("\nYou never gave him a real answer.")
        print("After graduation, the friendship changed.")
        rival_trust -= 3
        rival_suspicion += 2

    else:
        print("\nYou hesitate too long.")
        print(f"{rival_name} understands your silence.")
        rival_trust -= 2


def show_stats():
    print("\n====== CAREER STATUS ======")
    print(f"Lawyer: {player_name}")
    print(f"Chapter: {chapter}")
    print(f"Reputation: {reputation}")
    print(f"Bad Cases: {bad_cases}")
    print("===========================\n")


def witness_event():
    global witness_kidnapped, met_witness

    print("\nYou receive a message from an unknown number:")
    print('"I have proof Marcus Reed did not rob that store. We need to talk."')

    print("\nWhat do you do?")
    print("1. Tell them to come to your office")
    print("2. Meet them somewhere public")
    print("3. Ignore the message")

    choice = input("> ")

    if choice == "1":
        print("\nThey agree to come to your office...")
        print("But they never arrive.")
        print("Later, you hear reports of a possible kidnapping near your office.")
        witness_kidnapped = True

    elif choice == "2":
        print("\nYou arrange to meet them at a busy coffee shop.")
        print("They arrive nervous, constantly checking over their shoulder.")
        print("They give you information that supports Marcus's alibi.")
        met_witness = True

    elif choice == "3":
        print("\nYou ignore the message.")
        print("It may have been a trap... or it may have been your best lead.")

    else:
        print("\nYou wait too long to respond.")
        print("The person never contacts you again.")


def get_next_case():

    if chapter == 1:
        return {
            "title": "Bell's Corner Store Robbery",
            "client": "Marcus Reed",
            "charge": "Robbery",
            "summary": "Marcus Reed is accused of robbing a local convenience store."
        }

    if chapter == 2:

        if witness_kidnapped:
            return {
                "title": "The Missing Witness",
                "client": "Unknown",
                "charge": "Kidnapping investigation",
                "summary": "A person who claimed to have proof Marcus was innocent has disappeared.",
                "required_points": ["black_car", "witness_contact"],
                "evidence": {
                    "1": {
                        "name": "Office Security Footage",
                        "tag": "black_car",
                        "description": "Shows a black sedan near your office around the time the witness disappeared."
                    },
                    "2": {
                        "name": "Unknown Number Call Log",
                        "tag": "witness_contact",
                        "description": "Confirms the missing witness contacted you before disappearing."
                    },
                    "3": {
                        "name": "Broken Phone",
                        "tag": "weak",
                        "description": "Found near your office, but it is badly damaged."
                    }
                },
                "type": "kidnapped"
            }

        elif met_witness:
            return {
                "title": "The Threatened Witness",
                "client": "Witness Protection",
                "charge": "Witness intimidation",
                "summary": "Your witness is being threatened after coming forward.",
                "type": "threat"
            }

        else:
            return {
                "title": "Loose Ends",
                "client": "Marcus Reed",
                "charge": "Appeal preparation",
                "summary": "You have no witness, but something about the case still feels wrong.",
                "type": "no_witness"
            }

    if chapter == 3:
        return {
            "title": "The Bigger Picture",
            "client": "State vs Unknown",
            "charge": "Conspiracy",
            "summary": "The truth behind the cases begins to surface."
        }
    

    return None


def prosecutor_intro(case):
    global rival_suspicion

    if case["title"] == "The Corner Store Robbery":
        print("\nThe courtroom doors open.")
        print("The prosecutor walks in with a case file under his arm.")

        print(f"\nIt is {rival_name}.")
        print("Your old law school friend.")

        print(f'\n{rival_name}: "I was hoping this case would go to someone else."')
        print(f'{rival_name}: "Walk away from this one. Trust me."')

        print("\nWhat do you say?")
        print("1. Ask why he wants you off the case")
        print("2. Tell him Marcus deserves a defense")
        print("3. Joke like old friends")
        print("4. Accuse him of hiding something")

        choice = input("> ")

        if choice == "1":
            print(f'\nYou: "Why do you care if I take this case?"')
            print(f'{rival_name}: "Because some cases are not worth the damage they cause."')
            rival_suspicion += 1

        elif choice == "2":
            print(f'\nYou: "Marcus Reed deserves a defense."')
            print(f'{rival_name}: "Everyone says that until they lose something."')
            rival_suspicion += 1

        elif choice == "3":
            print(f'\nYou: "Since when do you warn opposing counsel?"')
            print(f'{rival_name} almost laughs, then looks away.')
            print(f'{rival_name}: "Since the world got complicated."')

        elif choice == "4":
            print(f'\nYou: "What are you hiding, Adrian?"')
            print(f'{rival_name} stiffens.')
            print(f'{rival_name}: "Careful. You do not know what you are stepping into."')
            rival_suspicion += 2

        else:
            print("\nYou say nothing.")
            print(f"{rival_name} watches you for a moment, then turns away.")


def investigation_phase(case):
    found_evidence = []
    visited_locations = []

    print("\n==============================")
    print("INVESTIGATION PHASE")
    print("==============================")
    print(f"Case: {case['title']}")
    print(f"Client: {case['client']}")
    print(f"Charge: {case['charge']}")
    print(case["summary"])

    if case["title"] == "The Corner Store Robbery":
        witness_event()

    while True:
        print("\nWhere do you want to go?")
        print("1. Visit Marcus at the holding cell")
        print("2. Visit Bell's Corner Store")
        print("3. Visit Elena Reed")
        print("4. Visit the gas station")
        print("5. Review case file")
        print("6. Go to trial")

        choice = input("> ")

        if choice == "1":
            print("\nYou visit Marcus Reed in the holding cell.")
            print('Marcus: "I swear I didn\'t do this. I was helping Elena."')

        elif choice == "2":
            print("\nYou visit Bell's Corner Store.")

            print("\nWhat do you inspect?")
            print("1. Ask about the robber")
            print("2. Check security footage")
            print("3. Look outside")

            store_choice = input("> ")

            if store_choice == "2":
                if "1" not in found_evidence:
                    found_evidence.append("1")
                    print("Collected: Security Camera clip")

            elif store_choice == "3":
                if "4" not in found_evidence:
                    found_evidence.append("4")
                    print("Collected: Black Car Photo")

        elif choice == "3":
            print("\nYou visit Elena Reed.")
            print('Elena: "Marcus called me during the robbery."')

            if "2" not in found_evidence:
                found_evidence.append("2")
                print("Collected: Phone Call Record")
        
        elif choice == "4":
            print("\nYou visit the gas station.")

            if "3" not in found_evidence:
                found_evidence.append("3")
                print("Collected: Gas Station Receipt")

        elif choice == "5":
            print("\nYou review the police case file.")

            if "5" not in found_evidence:
                found_evidence.append("5")
                print("Collected: Old Store Receipt")

        elif choice == "6":
            return found_evidence
        
        else:
            print("Invalid choice.")

def cross_examination(case, found_evidence):
    print("\n==============================")
    print("CROSS-EXAMINATION")
    print("==============================")

    print("\nStore Clerk Testimony:")
    print('1. "I clearly saw Marcus rob the store."')
    print('2. "It happened very fast."')
    print('3. "The lighting was poor."')

    statement_choice = input("\nWhich statement do you challenge? > ")

    print("\nChoose evidence to present.")
    print("Type evidence numbers seperated by comas.")
    print("Example: 1,3")

    for evidence_id in found_evidence:
        item = case["evidence"][evidence_id]
        print(f"{evidence_id}. {item['name']}")

    evidence_input = input("> ")

    selected_evidence = []

    for item in evidence_input.split(","):
        item = item.strip()
        if item in found_evidence:
            selected_evidence.append(item)

    selected_evidence = list(dict.fromkeys(selected_evidence))

    if len(selected_evidence) == 0:
        print("\nYou fail to present any usable evidence.")
        return -1
    
    print("\nYou present:")
    for evidence_id in selected_evidence:
        item = case["evidence"][evidence_id]
        print(f"- {item['name']}")

    score = 0

    if statement_choice == "1":
        if "1" in selected_evidence:
            print("\nThe security footage weakens the clerk's identification.")
            score += 1

        if "2" in selected_evidence:
            print("The phone record supports Marcus's alibi.")
            score += 1

        if "3" in selected_evidence:
            print("The gas station receipt helps support the timeline.")
            score += 1

        if "5" in selected_evidence:
            print("The old store receipt hurts your point because it places Marcus at the store earlier.")
            score -= 1

    elif statement_choice == "2":
        if "3" in selected_evidence:
            print("\nThe receipt helps show Marcus was busy buying jumper cables around the time of the robbery.")
            score += 1

        if "2" in selected_evidence:
            print("The phone record makes the timeline harder for the prosecution to explain.")
            score += 1

    elif statement_choice == "3":
        if "1" in selected_evidence:
            print("\nThe poor lighting makes the security footage more important than memory.")
            score += 1

    if "4" in selected_evidence:
        print("\nThe black car photo hints that someone else may have been involved.")
        score += 1

    if score >= 3:
        print("\nYour cross-examination lands hard.")
        print("The prosecution's story starts to fall apart.")
        return 2
    
    elif score >= 1:
        print("\nYou create reasonable doubt.")
        print("The jury is listening.")
        return 1
    
    else:
        print("\nYour evidence does not connect clearly.")
        print("The judge looks impatient.")
        return -1
    

def cross_exam_officer(case, found_evidence):
    print("\n==============================")
    print("CROSS-EXAMINATION: OFFICER DANIELS")
    print("==============================")

    print("\nOfficer Daniels Testimony:")
    print('1. "Marcus matched the suspect description."')
    print('2. "He was arrested near the store shortly after the robbery."')
    print('3. "The investigation gave us enough reason to charge him."')

    statement_choice = input("\nWhich statement do you challenge? > ")

    print("\nChoose evidence to present. Type evidence numbers separated by commas.")
    print("Example: 1,3")

    for evidence_id in found_evidence:
        item = case["evidence"][evidence_id]
        print(f"{evidence_id}. {item['name']}")

    evidence_input = input("> ")

    selected_evidence = []

    for item in evidence_input.split(","):
        item = item.strip()
        if item in found_evidence:
            selected_evidence.append(item)

    selected_evidence = list(dict.fromkeys(selected_evidence))

    if len(selected_evidence) == 0:
        print("\nYou fail to present any usable evidence.")
        return -1

    score = 0

    print("\nYou present:")
    for evidence_id in selected_evidence:
        item = case["evidence"][evidence_id]
        print(f"- {item['name']}")

    if statement_choice == "1":
        if "1" in selected_evidence:
            print("\nThe security footage shows the robber was taller than Marcus.")
            print("Officer Daniels admits the description was not exact.")
            score += 1

        if "2" in selected_evidence:
            print("The phone record creates doubt about Marcus being the robber.")
            score += 1

    elif statement_choice == "2":
        if "3" in selected_evidence:
            print("\nThe gas station receipt shows Marcus had a reason to be nearby.")
            print("Being near the store does not prove he committed the robbery.")
            score += 1

        if "2" in selected_evidence:
            print("The call record supports Marcus's timeline.")
            score += 1

    elif statement_choice == "3":
        if "5" in selected_evidence:
            print("\nThe case file shows the police relied on a thin description.")
            print("Officer Daniels admits no weapon was found on Marcus.")
            score += 1

        if "4" in selected_evidence:
            print("The black car photo shows there was another lead the police ignored.")
            score += 1

    if score >= 2:
        print("\nOfficer Daniels loses confidence under questioning.")
        print("The jury notices the investigation was weaker than it first appeared.")
        return 2

    elif score == 1:
        print("\nYou expose a weakness in the investigation.")
        print("It is not enough to destroy the case, but it creates doubt.")
        return 1

    else:
        print("\nOfficer Daniels holds firm.")
        print("Your questions do not shake the police version of events.")
        return -1
    
def objection_event():
    print("\nThe prosecutor says:")
    print('"The defendant was clearly identified and had no credible alibi."')

    print("\nDo you object?")
    print("1. Objection: Leading")
    print("2. Objection: Assumes facts not in evidence")
    print("3. Stay silent")

    choice = input("> ")

    if choice == "2":
        print("\nJudge: Sustained.")
        print("The statement is struck from the record.")
        return 1
    elif choice == "1":
        print("\nJudge: Overrules.")
        return -1
    else:
        print("\nYou let it pass.")
        return 0
    
def rival_reaction(case_strength):
    print("\n---")

    if case_strength >= 3:
        print("\nAdrian adjusts his stance, his confidence slipping for a moment.")
        print('"\nYou\'re pushing harder than I expected," he says quietly.')

    elif case_strength >=1:
        print("\nAdrian watches you carefully, measuring every move.")
        print('"He\'s not worried yet-but he\'s paying attention."')

    else:
        print("Adrian looks completely in control.")
        print('"This isn\'t going well for you," he says under his breath."')



def marcus_testimony(case_strength):
    print("\nMarcus Reed takes the stand.")
    print("He looks nervous, but determined.")

    print('\nYou: "Marcus, where were you at 9:15 PM?"')
    print('Marcus: "Helping my sister. Her car broke down two blocks away."')

    print('\nYou: "Did you rob Bell’s Corner Store?"')
    print('Marcus: "No. I swear I didn’t."')

    print("\nAdrian stands for cross-examination.")
    print(f'{rival_name}: "Isn’t it true you were inside Bell’s Corner Store earlier that day?"')
    print('Marcus: "Yes, but I didn’t rob it."')

    print(f'\n{rival_name}: "And you expect this jury to believe that is just a coincidence?"')
    print("Marcus hesitates.")

    print('\nMarcus: "I... I saw someone outside the store earlier."')
    print("The courtroom goes still.")

    print(f'\n{rival_name}: "Objection. Nonresponsive."')
    print("Judge: Sustained.")

    print("\nMarcus looks at you, shaken.")
    print("You realize he may know more than he told you.")

    print("\nHow do you redirect Marcus?")
    print("1. Calmly clarify why he was at the store earlier")
    print("2. Ask him to repeat his alibi")
    print("3. Object to Adrian's tone")
    print("4. Ask what he saw outside the store")
    print("5. Say nothing")

    choice = input("> ")

    if choice == "1":
        print('\nYou: "Why were you at the store earlier?"')
        print('Marcus: "To buy snacks before Elena called me. That’s all."')
        print("The explanation is simple, and that makes it believable.")
        return case_strength + 1

    elif choice == "2":
        print('\nYou: "Tell the jury again where you were when the robbery happened."')
        print('Marcus: "With Elena. I was helping her with her car."')
        print("The jury hears the alibi one more time.")
        return case_strength + 1

    elif choice == "3":
        print('\nYou: "Objection, argumentative."')
        print("Judge: Sustained.")
        print("Adrian sits down, frustrated.")
        return case_strength + 1

    elif choice == "4":
        print('\nYou: "Marcus, what did you see outside the store?"')
        print("Marcus swallows hard.")
        print('Marcus: "A black car. Same one I saw near Elena’s street later."')

        print("\nA murmur moves through the courtroom.")
        print(f"{rival_name}'s face changes for half a second before he hides it.")

        print(f'\n{rival_name}: "Objection. Speculation."')
        print("Judge: Overruled. The witness may answer what he personally observed.")

        print('\nMarcus: "There was a man talking to the driver. I couldn’t see his face."')
        print("The black car is no longer just a loose detail.")
        print("It is becoming a pattern.")

        return case_strength + 2

    else:
        print("\nYou stay silent.")
        print("Marcus looks isolated on the stand.")
        print(f"{rival_name} lets the silence do the damage.")
        return case_strength - 1
    
            
        
def trial_phase(case, found_evidence):
    global career_score, reputation, morality, money, bad_cases, rival_score
    global rival_suspicion, rival_trust

    print("\n==============================")
    print("TRIAL PHASE")
    print("==============================")
    print(f"You are defending {case['client']}.")

    case_strength = 0

    prosecutor_intro(case)

    print("\nThe judge enters. Everyone rises.")
    print("The courtroom settles into silence.")
    print(f"{rival_name} stands at the prosecution table, calm on the outside.")
    print("But you know him well enough to notice tension in his jaw.")

    correct_tags = []

    for evidence_id in found_evidence:
        tag = case["evidence"][evidence_id]["tag"]
        correct_tags.append(tag)

    case_strength = 0

    for required in case["required_points"]:
        if required in correct_tags:
            case_strength += 1

    if case["title"] == "The Corner Store Robbery":
        if met_witness:
            print("\nBefore testimony begins, your mystery witness gives you one last detail.")
            print("They saw another man near the store minutes before the robbery.")
            print(f"When you glance across the aisle, {rival_name} refuses to meet your eyes.")
            case_strength += 1
            rival_suspicion += 1

        if witness_kidnapped:
            print("\nThe empty seat behind you feels impossible to ignore.")
            print("Someone who claimed to have proof is now missing.")
            print(f"{rival_name} looks at that empty seat once, then quickly looks away.")
            case_strength -= 1
            rival_suspicion += 2

    print("\nThe prosecution calls the store clerk.")
    print("Adrian walks slowly toward the witness stand.")

    print(f'{rival_name}: "Did you see the person who robbed Bell’s Corner Store?"')
    print('Store Clerk: "Yes... I think so."')

    print(f'{rival_name}: "Do you see that person in this courtroom?"')
    print('Store Clerk: "Marcus Reed."')

    print("The courtroom gets quiet.")
    print("Marcus lowers his eyes.")
    print("This is your moment to decide how you want to fight.")

    obj = objection_event()
    case_strength += obj

    cross_result = cross_examination(case, found_evidence)

    if cross_result == 2:
        case_strength += 2
    elif cross_result == 1:
        case_strength += 1
    else:
        case_strength -= 1

    
    if cross_result == 2:
        print("\nThe jury leans forward. You've got their attention.")
    elif cross_result == 1:
        print("\nSome jurors exchange looks. They're starting to doubt.")
    else:
        print("\nThe moment slips. The prosecution regains control.")   

    rival_reaction(case_strength)

    print("\nThe prosecution calls Officer Daniels.")
    print(f'{rival_name}: "Officer, why did you arrest Marcus Reed?"')
    print('Officer Daniels: "He was near the scene and matched the description."')
    print(f'{rival_name}: "Did you believe you had enough to proceed?"')
    print('Officer Daniels: "At the time, yes."')

    officer_result = cross_exam_officer(case, found_evidence)

    if officer_result == 2:
        case_strength += 2
    elif officer_result == 1:
        case_strength += 1
    else:
        case_strength -= 1

    if officer_result == 2:
        print("\nThe jury starts to see the investigation differently.")
    elif officer_result == 1:
        print("\nYou create another crack in the prosecution's case.")
    else:
        print("\nThe officer's testimony strengthens the prosecution's argument.")

    case_strength = marcus_testimony(case_strength)
    rival_reaction(case_strength)

    
    print("\nChoose your courtroom approach:")
    print("1. Carefully challenge the timeline")
    print("2. Focus on the unreliable identification")
    print("3. Make the case about police rushing to judgment")
    print("4. Pressure the witness aggressively")
    print("5. Bend the truth to protect your client")

    strategy = input("> ")

    if strategy == "1":
        print("\nYou walk the jury through the minutes before the robbery.")
        print("The phone call. The gas station receipt. The distance from the store.")
        print("For the first time, the prosecution's version of events feels fragile.")
        case_strength += 1
        reputation += 1

    elif strategy == "2":
        print("\nYou slow the courtroom down.")
        print("The clerk only saw the robber for seconds. They were terrified. The lighting was poor.")
        print("You do not accuse them of lying. You show the jury they could be mistaken.")
        case_strength += 1
        morality += 1

    elif strategy == "3":
        print("\nYou turn the focus toward the investigation.")
        print("Officer Daniels admits Marcus was arrested because he was nearby and matched a vague description.")
        print("The jury notices what the police did not check.")
        case_strength += 1
        reputation += 1

    elif strategy == "4":
        print("\nYour questioning becomes sharp.")
        print("The clerk breaks down on the stand.")
        print("The judge warns you, and the jury looks uncomfortable.")
        case_strength -= 1
        reputation -= 1
        morality -= 1

    elif strategy == "5":
        print("\nYou imply things you cannot fully prove.")
        print("It works for a moment, but you feel the line under your feet move.")
        case_strength += 1
        morality -= 2
        rival_score += 1

        print(f"\n{rival_name} watches you carefully.")
        print("For a second, he almost looks disappointed.")

    else:
        print("\nYou hesitate.")
        print("The silence lasts too long, and the prosecution regains control.")
        case_strength -= 1

    print("\nClosing arguments begin.")

    if case_strength >= 4:
        print("\nYou do not need theatrics.")
        print("You simply show the jury what the state failed to prove.")
        print("The timeline does not hold. The identification is uncertain. The evidence points elsewhere.")

        print("\nHours later, the jury returns.")
        print('"Not guilty."')

        print("\nMarcus lowers his head into his hands.")
        print("His sister begins to cry behind you.")
        print(f"Across the courtroom, {rival_name} closes his folder without a word.")

        print("\nBut the victory does not feel clean.")
        print("Someone wanted this case buried.")
        print("And now they know you refused to walk away.")

        career_score += 10
        reputation += 2
        money += 300
        case_history.append({"case": case["title"], "result": "clean victory"})

    elif case_strength >= 2:
        print("\nYour defense creates doubt, but not certainty.")
        print("The jury listens. Some believe you. Some do not.")
        print("The room feels divided.")

        print("\nWhen the jury returns, the verdict is complicated.")
        print("Marcus avoids the worst possible outcome, but he is not fully free.")
        print("The case ends with a reduced charge and a deal he never should have had to take.")

        print(f"\n{rival_name} looks relieved.")
        print("Not happy. Relieved.")
        print("That bothers you more than anger would have.")

        career_score += 3
        reputation += 1
        money += 200
        bad_cases += 1
        rival_score += 1
        case_history.append({"case": case["title"], "result": "partial outcome"})

    else:
        print("\nThe trial slips away from you.")
        print("The prosecution controls the story.")
        print("Your evidence is too thin, your questions too late.")

        print("\nThe jury returns.")
        print("Marcus is convicted.")

        print("\nHe does not yell.")
        print("He only turns to you and asks, quietly, why no one believed him.")

        print(f"\n{rival_name} avoids looking at you as the courtroom empties.")
        print("Whatever he knows, he is still keeping it hidden.")

        career_score -= 8
        reputation -= 2
        money += 100
        bad_cases += 1
        rival_score += 2
        case_history.append({"case": case["title"], "result": "devastating loss"})

    if rival_suspicion >= 4:
        print("\nAs you leave the courthouse, you notice Adrian standing alone near the back exit.")
        print("He is speaking into his phone.")
        print("When he sees you, he ends the call immediately.")
        print("For the first time, you wonder whether your old friend is afraid of you...")
        print("or afraid for you.")


def career_consequences():
    global morality, reputation, money

    print("\n==============================")
    print("AFTERMATH")
    print("==============================")

    if len(case_history) >= 2:
        last_case = case_history[-1]
        previous_case = case_history[-2]

        if "victory" in last_case["result"] and "victory" in previous_case["result"]:
            print("Your recent work is getting attention around the courthouse.")
            reputation += 1
            money += 100

        if "loss" in last_case["result"] and "loss" in previous_case["result"]:
            print("People are starting to question whether you are ready for cases this serious.")
            reputation -= 1

    if morality <= -5:
        print("You hear whispers that you are willing to cross lines other attorneys will not.")

    if reputation >= 6:
        print("Your name is becoming respected in the legal world.")


def check_game_over():
    global game_over

    if money <= -500:
        game_over = True
        return True

    if bad_cases >= 3:
        game_over = True
        return True

    if career_score <= -20:
        game_over = True
        return True

    if rival_score >= 15:
        game_over = True
        return True

    if chapter > 3:
        game_over = True
        return True

    return False


def ending():
    print("\n==============================")
    print("FINAL ENDING")
    print("==============================")

    print("\nCase History:")
    for record in case_history:
        print(f"- {record['case']}: {record['result']}")

    print("\nCareer Ending:")

    if morality <= -6:
        print("CORRUPT ATTORNEY ENDING")
        print("You exposed corruption around you, but became too comfortable with it yourself.")

    elif bad_cases >= 3:
        print("DISGRACED LAWYER ENDING")
        print("Too many people trusted you with their futures, and too many were left behind.")

    elif rival_score >= 15:
        print("RIVAL VICTORY ENDING")
        print(f"{rival_name} stayed one step ahead until the truth disappeared with him.")

    elif career_score >= 25 and reputation >= 5:
        print("LEGENDARY DEFENSE ATTORNEY ENDING")
        print("You became known as the attorney who kept fighting when everyone told you to stop.")

    elif career_score >= 10:
        print("WORKING ATTORNEY ENDING")
        print("You survived the hardest early years of your legal career, but the city still has secrets.")

    else:
        print("UNCERTAIN FUTURE ENDING")
        print("Your career continues, but the truth remains dangerous.")

    print("==============================")


def main():
    global chapter

    intro()
    law_school_flashback()

    while not game_over:
        show_stats()

        case = get_next_case()

        if case is None:
            break

        found_evidence = investigation_phase(case)
        trial_phase(case, found_evidence)
        career_consequences()

        chapter += 1

        if check_game_over():
            break

    ending()


main() 