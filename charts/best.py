from analysis import Analysis

analysis = Analysis()


objective = 6
generation = 1000
runs = 30
query = "best"
subplots = 1

coverage_bins = 1
qdscore_bins = 36**3

path = "./best"
filename = "temp.png"

parameters = [

    {"algorithm" : "qdpy",   "file_index" : 2000, "generation" : 2000, "experiment" : "fitness-from-median-comms-150", "repertoire" : "baseline", "label" : "Baseline"},
    {"algorithm" : "ga",     "file_index" : 1000, "generation" : 1,    "experiment" : "axis-mutation-comms-150",       "repertoire" : "bins-12",  "label" : "1"},
    {"algorithm" : "ga",     "file_index" : 1000, "generation" : 10,   "experiment" : "axis-mutation-comms-150",       "repertoire" : "bins-12",  "label" : "10"},
    {"algorithm" : "ga",     "file_index" : 1000, "generation" : 100,  "experiment" : "axis-mutation-comms-150",       "repertoire" : "bins-12",  "label" : "100"},
    {"algorithm" : "ga",     "file_index" : 1000, "generation" : 1000, "experiment" : "axis-mutation-comms-150",       "repertoire" : "bins-12",  "label" : "1000"},
]


analysis.drawOneGenerationCombo(path, filename, query, objective, parameters, coverage_bins, qdscore_bins, runs, generation, subplots)
