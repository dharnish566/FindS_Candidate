import pandas as pd

df = pd.read_csv("weather_dataset_1500.csv")

X = df.iloc[:, :-1].values.tolist() 
y = df.iloc[:, -1].values.tolist() 

def findS(X, y):
    hypothesis = ['Ø'] * len(X[0])
    for i, val in enumerate(y):
        if val == 'Yes':
            if hypothesis == ['Ø'] * len(X[0]):
                hypothesis = X[i].copy()
            else:
                for j in range(len(hypothesis)):
                    if hypothesis[j] != X[i][j]:
                        hypothesis[j] = '?'
    return hypothesis

def candidate_elimination(X, y):
    n_features = len(X[0])
    S = ['Ø'] * n_features
    G = [['?' for _ in range(n_features)]]

    def is_consistent(hypo, instance):
        return all(h == '?' or h == val for h, val in zip(hypo, instance))

    for i, instance in enumerate(X):
        if y[i] == 'Yes':
            G = [g for g in G if is_consistent(g, instance)]

            for attr in range(n_features):
                if S[attr] == 'Ø':
                    S[attr] = instance[attr]
                elif S[attr] != instance[attr]:
                    S[attr] = '?'

        elif y[i] == 'No':
            G_new = []
            for g in G:
                if is_consistent(g, instance):
                    for attr in range(n_features):
                        if g[attr] == '?':
                            values = set(x[attr] for x in X if y[X.index(x)] == 'Yes')
                            for val in values:
                                if val != instance[attr]:
                                    new_hypo = g.copy()
                                    new_hypo[attr] = val
                                    if is_consistent(S, new_hypo):
                                        G_new.append(new_hypo)
                else:
                    G_new.append(g)
            G = G_new

    return [S] if S != ['Ø'] * n_features else [], G

s_final, g_final = candidate_elimination(X, y)
finds_output = findS(X, y)


print("🧠 Find-S Hypothesis:")
print("  ", finds_output)

print("\n📊 Candidate Elimination Output:")

if s_final and s_final != [['Ø'] * len(s_final[0])]:
    print("✔️ Specific Boundary (S):")
    for hypo in s_final:
        print("  ", hypo)
else:
    print("❌ Specific Boundary (S) is empty or invalid.")

if g_final:
    print("\n✔️ General Boundary (G):")
    for hypo in g_final:
        print("  ", hypo)
else:
    print("❌ General Boundary (G) is empty.")