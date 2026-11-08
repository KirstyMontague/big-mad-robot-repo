import math
import numpy
import os
from pathlib import Path

class eaParams():

    def __init__(self):

        self.characteristics = 3
        self.start_point = "final"
        self.max_items_per_bin = 1
        self.nb_bins = [8,8,8]
        self.fitness_domain = [(0., numpy.inf)]
        self.show_warnings = True
        self.printOffspring = False
        self.printContainer = False
        self.usingNewGrid = True

        self.num_threads = 8

        self.deapSeed = 0
        self.indexes = [0]
        self.bias = -1
        self.bias_interval = 0
        self.penalty = 1.0
        self.populationSize = 25
        self.mutation = "individual"
        self.tournament = "selTournament"
        self.fitness_function = "mean"

        self.start_gen   = 0
        self.generations = 0

        self.using_repertoire = False
        self.repertoire_type = "qd"
        self.bins_per_axis = 1
        self.baseline = "baseline"

        self.readCheckpoint = False
        self.loadCheckpoint = False
        self.saveCheckpoint = False

        self.useArchive = False
        self.saveOutput = False
        self.saveCSV = False
        self.saveContainer = False

        self.stop = False

        self.projects = ["objectives_in_fitness_function",
                         "objectives_cast_to_grid",
                         "generic_subbehaviours_in_fitness_function",
                         "subbehaviours_cast_to_grid_perceived",
                         "subbehaviours_cast_to_grid_absolute",
                         "straight_to_foraging",
                         "multi_food_foraging_with_subbehaviours",
                         "multi_nest_and_food",
                         "generic_multi_nest_and_food",
                         "heterogeneous_genetic_algorithm"]

        self.project = "objectives_in_fitness_function"

        self.experiment = "vanilla"
        self.experiments = []
        self.command_line_args = []

        self.sub_behaviours = ["increaseDensity", "gotoNest", "gotoFood", "reduceDensity", "goAwayFromNest", "goAwayFromFood"]
        self.objectives = ["density", "nest", "food", "idensity", "inest", "ifood-perceived-position", "foraging"]
        self.max_objectives = len(self.objectives)

        self.description = ""
        for index in self.indexes:
            self.description += self.objectives[index]+"-"
        self.description = self.description[0:-1]

        self.populationSize *= len(self.indexes)
        self.tournamentSize = 2 + len(self.indexes)
        self.features = len(self.indexes)
        self.repertoire_size = self.bins_per_axis ** self.characteristics

        self.best_save_period = 10 # save best individual for each objective to current.txt
        self.save_period = 1000 # save checkpoint, check duplicates
        self.csv_save_period = 1000 # save csv, save archive
        self.csv_save_interval = 1
        if self.description == "foraging" and not self.using_repertoire:
            self.save_period = 2200
            self.csv_save_period = 2200

        self.output_interval = 10
        self.verbose_interval = 10
        self.output_to_file = True

        if self.description != "foraging":
            self.using_repertoire = False
            self.features_domain = [(-40.0, 40.0), (-40.0, 40.0), (0.0, 1.0)]
        else:
            self.features_domain = [(-200.0, 200.0), (-200.0, 200.0), (0.0, 1.0)]

        if self.usingNewGrid:
            for i in range(len(self.features_domain)):
                self.features_domain[i] = list(self.features_domain[i])
        self.src_bins = self.nb_bins
        self.src_domain = self.features_domain

        self.printEliteScores = False
        self.printFitnessScores = False
        self.printBestIndividuals = False
        self.printAllIndividuals = False
        self.printExtrema = False

        self.saveBestIndividuals = True
        self.saveAllIndividuals = True

        self.eaRunSleep = 0.0
        self.genSleep = 0.0
        self.evalSleep = 0.0
        self.trialSleep = 0.0

        # arena parameters
        self.sqrt_robots = 3
        self.iterations = 5
        self.comms_range = 100
        self.velocity = 5.0
        self.formation = "random"
        self.arena_layout = 1

        self.trial_length = 20
        if self.description == "foraging":
            self.trial_length = 100
        if self.project in ["multi_food_foraging_with_subbehaviours", "straight_to_foraging"]:
            self.trial_length = 200

        # food and nest parameters
        self.nest_radius = 0.5
        self.food_radius = 0.5
        self.arena_params = [0.5, 0.7]

        # evaluation parameters for testing
        self.unseenIterations = 10
        self.unseenParams = [.3, .4, .5, .6, .7, .8, .9, 1.0]

        self.crossoverProbability = 0.8
        self.mutSRProbability = 0.05         # mutUniform
        self.mutSSProbability = 0.1          # mutShrink
        self.mutNRProbability = 0.5          # mutNodeReplacement

        # timesteps required to turn and move, and total timesteps available
        self.turn180 = 72
        self.forwards1m = 160
        self.totalSteps = 2400

        self.nodes = {}

        with open("../path.txt", "r") as f:
            for line in f:
                data = line.split(":")
                if data[0] == "path": path = data[1][0:-1]

        with open(path, "r") as f:
            for line in f:
                data = line.split(":")
                if data[0] == "home": self.home_path = data[1][0:-1]
                if data[0] == "local": self.local_path = data[1][0:-1]
                if data[0] == "shared": self.shared_path = data[1][0:-1]
                if data[0] == "input": self.input_path = data[1][0:-1]
                if data[0] == "output": self.output_path = data[1][0:-1]
                if data[0] == "subbehaviours": self.subbehaviours_path = data[1][0:-1]
                if data[0] == "foraging": self.foraging_path = data[1][0:-1]

        working_directory = os.getcwd()
        self.algorithm = working_directory.split("/")[-1]

        if "repro" in self.shared_path:
            self.saveCheckpoint = False
            self.saveOutput = False
            self.saveCSV = False

        self.cancelled = "repro" in self.shared_path

    def basePath(self):
        path = self.shared_path+"/"+self.algorithm
        path += self.directoryPath()
        return path

    def directoryPath(self, experiment = "", description = ""):

        if experiment == "": experiment = self.experiment
        if description == "": description = self.description

        path = "/"+experiment+"/"+description

        if self.project == "straight_to_foraging" and self.arena_layout == 9:
            path += "/straight_to_foraging/bias"+str(self.bias)

        elif description == "foraging":
            if self.algorithm == "ga":
                if self.project == "heterogeneous_genetic_algorithm":
                    path += "/bins-"+str(self.src_bins[0])
            elif self.using_repertoire:
                path += "/"+self.repertoire_type+str(self.repertoire_size)
            else:
                path += "/"+self.baseline

        return path

    def path(self): return self.basePath()+"/"+str(self.deapSeed)+"/"

    def csvInputFilename(self, gen, query): return self.path()+"/"+query+str(gen)+"-"+str(self.deapSeed)+".csv"
    def csvOutputFilename(self, gen, query): return self.path()+"/"+query+str(gen)+"-"+str(self.deapSeed)+".csv"

    def checkpointInputFilename(self, gen): return self.path() + "checkpoint-"+self.description+"-"+str(self.deapSeed)+"-"+str(gen)
    def checkpointOutputFilename(self, gen): return self.path() + "checkpoint-"+self.description+"-"+str(self.deapSeed)+"-"+str(gen)

    def input_filename(self): return self.path() + "seed"+str(self.deapSeed)+"-"+self.start_point+".p"
    def iteration_filename(self): return self.path() + "seed"+str(self.deapSeed)+"-iteration%i.p"
    def final_filename(self): return self.path() + "seed"+str(self.deapSeed)+"-final.p"

    def makePaths(self):

        if self.experiment == "":
            self.experiment = "vanilla"

        self.console("\nPath: "+self.path())

        if not self.local_path.endswith("/"+str(self.deapSeed)):
            self.local_path += "/"+str(self.deapSeed)

        Path(self.local_path+"/").mkdir(parents=False, exist_ok=True)

        if self.saveOutput or self.saveCSV or self.saveCheckpoint or self.saveContainer:
            Path(self.path()).mkdir(parents=True, exist_ok=True)

    def deleteTempFiles(self):

        if os.path.exists(self.local_path+"/runtime.txt"):
            os.remove(self.local_path+"/runtime.txt")
        if os.path.exists(self.local_path+"/current.txt"):
            os.remove(self.local_path+"/current.txt")
        os.remove(self.local_path+"/configuration.txt")

        if len(os.listdir(self.local_path)) == 0:
            os.rmdir(self.local_path)

    def configure(self):
        lines = []
        for arg in self.command_line_args:
            lines.append(arg)
        with open(self.shared_path+"/config.txt", "r") as f:
            for line in f:
                lines.append(line)
        for line in lines:
            if "output_to_file" in line:
                self.applyParameter(line)
                self.console("")
        for line in lines:
            if "output_to_file" not in line:
                self.applyParameter(line)
        self.runtime()

    def runtime(self):
        permitted = ["generations", "genSleep", "evalSleep", "trialSleep",
                     "saveContainer", "saveCheckpoint",
                     "printEliteScores", "printFitnessScores", "printBestIndividuals", "printExtrema",
                     "output_to_file", "output_interval", "verbose_interval", "stop", "cancel"]
        with open(self.shared_path+"/runtime.txt", "r") as f:
            for line in f:
                data = line.split()
                if len(data) > 0:
                    if data[0] in permitted:
                        self.applyParameter(line)
                    else:
                        self.console(data[0] +" not supported at runtime")
        if os.path.exists(self.local_path+"/runtime.txt"):
            with open(self.local_path+"/runtime.txt", 'r') as f:
                for line in f:
                    data = line.split()
                    if len(data) > 0 and data[0] in permitted:
                        self.applyParameter(line)
        if self.cancelled:
            self.stop = True
            self.saveOutput = False
            self.saveCheckpoint = False
            self.saveContainer = False
            self.saveCSV = False
            self.generations = 0
        elif self.stop:
            self.generations = 0

    def applyParameter(self, line):
        self.console(line.strip('\t\n\r'))
        data = line.split()
        if len(data) > 0:
            self.update(data)

    def update(self, data):

        if data[0] == "project" and len(data) > 1:
            self.project = data[1]

        if data[0] == "experiment" and len(data) > 1:
            self.experiment = data[1]

        if data[0] == "experiments":
            self.experiments = []
            for i in range(1, len(data)):
                self.experiments.append(data[i])
            self.experiment = self.experiments[0]

        if data[0] == "objectives" and len(data) > 1:
            self.objectives = []
            for objective in data[1:]:
                self.objectives.append(objective)
            self.max_objectives = len(self.objectives)

        if data[0] == "indexes" and len(data) > 1:
            self.indexes = []
            for objective in data[1:]:
                self.indexes.append(int(objective))

            description = ""
            for index in self.indexes:
                description += self.objectives[index]+"-"
            self.description = description[0:-1]

            self.populationSize *= len(self.indexes)
            self.tournamentSize = 2 + len(self.indexes)
            self.features = len(self.indexes)
            self.repertoire_size = self.bins_per_axis ** self.characteristics

        if data[0] == "using_repertoire":
            if self.description == "foraging":
                self.using_repertoire = False if data[1] == "False" else True

        if data[0] == "repertoire_type":
            self.repertoire_type = data[1]

        if data[0] == "bins_per_axis":
            self.bins_per_axis = int(data[1])
            self.repertoire_size = self.bins_per_axis ** self.characteristics

        if data[0] == "nb_bins" and len(data) > 1:
            self.nb_bins = []
            for bins in data[1:]:
                self.nb_bins.append(int(bins))

        if data[0] == "domain" and len(data) > 1:
            self.features_domain = []
            for i in range(1, len(data), 2):
                if self.usingNewGrid:
                    self.features_domain.append([float(data[i]), float(data[i+1])])
                else:
                    self.features_domain.append((float(data[i]), float(data[i+1])))

        if data[0] == "src_bins" and len(data) > 1:
            self.src_bins = []
            for bins in data[1:]:
                self.src_bins.append(int(bins))

        if data[0] == "src_domain" and len(data) > 1:
            self.src_domain = []
            for i in range(1, len(data), 2):
                if self.usingNewGrid:
                    self.src_domain.append([float(data[i]), float(data[i+1])])
                else:
                    self.src_domain.append((float(data[i]), float(data[i+1])))

        if data[0] == "mutation":
            permitted = ["individual", "axes"]
            if data[1] not in permitted:
                self.console("\nMutation operator "+data[1]+" not supported\n")
                self.cancelled = True
            else:
                self.mutation = data[1]

        if data[0] == "tournament":
            permitted = ["agnosticTournament", "biasedTournament", "multiFoodMaxTournament",
                         "multiFoodTournament", "multiFoodFloorTournament", "selTournament"]
            if data[1] not in permitted:
                self.console("\n"+data[1]+" tournament not supported\n")
                self.cancelled = True
            elif data[1] == "biasedTournament" and not self.usingNewGrid:
                self.console("\nBias is not supported by qdpy\n")
                self.cancelled = True
            else:
                self.tournament = data[1]

        if data[0] == "fitness_function":
            permitted = ["mean", "hybrid", "median"]
            if data[1] not in permitted:
                self.console("\nFitness function "+data[1]+" not supported\n")
                self.cancelled = True
            else:
                self.fitness_function = data[1]

        if data[0] == "arena_params" and len(data) > 1:
            self.arena_params = []
            for param in data[1:]:
                self.arena_params.append(float(param))

        if data[0] == "baseline": self.params.baseline = data[1]
        if data[0] == "bias": self.bias = int(data[1])
        if data[0] == "bias_interval": self.bias_interval = int(data[1])
        if data[0] == "penalty": self.penalty = float(data[1])
        if data[0] == "sqrt_robots": self.sqrt_robots = int(data[1])
        if data[0] == "formation": self.formation = data[1]
        if data[0] == "arena_layout": self.arena_layout = int(data[1])
        if data[0] == "tournamentSize": self.tournamentSize = int(data[1])
        if data[0] == "population_size": self.populationSize = int(data[1])
        if data[0] == "food_radius": self.food_radius = float(data[1])
        if data[0] == "nest_radius": self.nest_radius = float(data[1])
        if data[0] == "comms_range": self.comms_range = float(data[1])
        if data[0] == "velocity": self.velocity = float(data[1])
        if data[0] == "iterations": self.iterations = int(data[1])
        if data[0] == "trial_length": self.trial_length = int(data[1])
        if data[0] == "loadCheckpoint": self.loadCheckpoint = True if data[1] == "True" else False
        if data[0] == "start_gen": self.start_gen = int(data[1])
        if data[0] == "generations": self.generations = int(data[1])
        if data[0] == "genSleep": self.genSleep = float(data[1])
        if data[0] == "evalSleep": self.evalSleep = float(data[1])
        if data[0] == "trialSleep": self.trialSleep = float(data[1])
        if data[0] == "printEliteScores": self.printEliteScores = True if data[1] == "True" else False
        if data[0] == "printFitnessScores": self.printFitnessScores = True if data[1] == "True" else False
        if data[0] == "printBestIndividuals": self.printBestIndividuals = True if data[1] == "True" else False
        if data[0] == "printContainer": self.printContainer = True if data[1] == "True" else False
        if data[0] == "printOffspring": self.printOffspring = True if data[1] == "True" else False
        if data[0] == "printExtrema": self.printExtrema = True if data[1] == "True" else False
        if data[0] == "useArchive": self.useArchive = True if data[1] == "True" else False
        if data[0] == "saveOutput": self.saveOutput = True if data[1] == "True" else False
        if data[0] == "saveCSV": self.saveCSV = True if data[1] == "True" else False
        if data[0] == "readCheckpoint": self.readCheckpoint = True if data[1] == "True" else False
        if data[0] == "loadCheckpoint": self.loadCheckpoint = True if data[1] == "True" else False
        if data[0] == "saveCheckpoint": self.saveCheckpoint = True if data[1] == "True" else False
        if data[0] == "saveContainer": self.saveContainer = True if data[1] == "True" else False
        if data[0] == "save_period": self.save_period = int(data[1])
        if data[0] == "csv_save_period": self.csv_save_period = int(data[1])
        if data[0] == "csv_save_interval": self.csv_save_interval = int(data[1])
        if data[0] == "best_save_period": self.best_save_period = int(data[1])
        if data[0] == "output_to_file": self.output_to_file = False if data[1] == "False" else True
        if data[0] == "output_interval": self.output_interval = int(data[1])
        if data[0] == "verbose_interval": self.verbose_interval = int(data[1])
        if data[0] == "num_threads": self.num_threads = int(data[1])

        if data[0] == "stop":
            if len(data) > 1 and data[1] == "False":
                self.stop = False
            else:
                self.stop = True

        if data[0] == "cancel":
            self.cancelled = True

    def console(self, text):
        if self.output_to_file:
            with open(self.shared_path+"/"+self.algorithm+"/console"+str(self.deapSeed)+".txt", "a") as f:
                f.write(text+"\n")
        else:
            print(text)

    def arenaOffset(self, offset):

        distance = self.nest_radius + self.food_radius + offset

        if self.arena_layout == 2:
            return distance / 2

        elif self.arena_layout == 3:
            return math.sqrt((distance * distance) / 2)

        else:
            return offset

    def getRepertoireFilename(self):
        filename = self.shared_path+"/"+self.algorithm+"/"+self.experiment+"/"+self.description+"/"
        filename += self.repertoire_type+str(self.repertoire_size)+"/sub-behaviours.txt"
        return filename

    def getSubbehavioursFromFile(self):

        names = []

        filename = self.getRepertoireFilename()
        with open(filename, "r") as f:
            for line in f:
                first = line[0:line.find(" ")]
                names.append(first)
                if self.project == "multi_food_foraging_with_subbehaviours" and "gotoNest" in first:
                    names.append(first.replace("Nest", "Food1"))
                    names.append(first.replace("Nest", "Food2"))
                    names.append(first.replace("Nest", "Food3"))

        return names

    def addNodes(self, pset):

        primitives = ["seqm", "selm", "probm"]

        if self.using_repertoire:
            if self.project == "multi_food_foraging_with_subbehaviours":
                conditions = ["ifInNest",
                              "ifOnFood1", "ifOnFood2", "ifOnFood3",
                              "ifGotFood1", "ifGotFood2", "ifGotFood3"]
            else:
                conditions = ["ifGotFood1", "ifOnFood1", "ifInNest"]

        elif self.project in ["legacy", "objectives_in_fitness_function"]:
            conditions = ["ifInNest", "ifNestToLeft", "ifNestToRight",
                          "ifGotFood", "ifOnFood", "ifFoodToLeft", "ifFoodToRight",
                          "ifRobotToLeft", "ifRobotToRight"]

        elif self.project in ["straight_to_foraging", "heterogeneous_genetic_algorithm"]:
            conditions = ["ifInNest", "ifNestToLeft", "ifNestToRight", 
                          "ifGotFood1", "ifOnFood1", "ifFoodToLeft1", "ifFoodToRight1",
                          "ifGotFood2", "ifOnFood2", "ifFoodToLeft2", "ifFoodToRight2",
                          "ifGotFood3", "ifOnFood3", "ifFoodToLeft3", "ifFoodToRight3",
                          "ifRobotToLeft", "ifRobotToRight"]

        elif self.description == "foraging":
            conditions = ["ifInNest", "ifNestToLeft", "ifNestToRight",
                          "ifGotFood1", "ifOnFood1", "ifFoodToLeft1", "ifFoodToRight1",
                          "ifRobotToLeft", "ifRobotToRight"]

        else:
            conditions = ["ifInNest", "ifNestToLeft", "ifNestToRight",
                          "ifOnFood1", "ifFoodToLeft1", "ifFoodToRight1",
                          "ifRobotToLeft", "ifRobotToRight"]

        if self.using_repertoire:
            if self.project == "multi_food_foraging_with_subbehaviours":
                actions = ["increaseDensity", "reduceDensity", "gotoNest", "gotoFood1", "gotoFood2", "gotoFood3"]
            else:
                actions = ["increaseDensity", "gotoNest", "gotoFood", "reduceDensity", "goAwayFromNest", "goAwayFromFood"]
        else:
            actions = ["stop", "f", "fl", "fr", "r", "rl", "rr"]

        robot = robotObject()
        robot.makeCompositionNodes(primitives)
        robot.makeTerminalNodes("conditions", conditions)

        if self.using_repertoire:
            robot.makeRepertoireNodes(actions, self.repertoire_size)
        else:
            robot.makeTerminalNodes("actions", actions)

        for i in range(3):
            self.nodes['selm'+str(i+2)] = True; pset.addPrimitive(robot.selm[i], i+2)
            self.nodes['seqm'+str(i+2)] = True; pset.addPrimitive(robot.seqm[i], i+2)
            self.nodes['probm'+str(i+2)] = True; pset.addPrimitive(robot.probm[i], i+2)

        for node in conditions:
            self.nodes[node] = True; pset.addCondition(robot.conditions[node])

        if self.using_repertoire:
            names = self.getSubbehavioursFromFile()
            for i in range(self.repertoire_size):
                index = str(i+1)
                if 'increaseDensity'+index in names:
                    self.nodes['increaseDensity'+index] = True
                    pset.addAction(robot.increaseDensity[i])
                if 'reduceDensity'+index in names:
                    self.nodes['reduceDensity'+index] = True
                    pset.addAction(robot.reduceDensity[i])
                if 'gotoNest'+index in names:
                    self.nodes['gotoNest'+index] = True
                    pset.addAction(robot.gotoNest[i])
                if 'goAwayFromNest'+index in names:
                    self.nodes['goAwayFromNest'+index] = True
                    pset.addAction(robot.goAwayFromNest[i])
                if 'goAwayFromFood'+index in names:
                    self.nodes['goAwayFromFood'+index] = True
                    pset.addAction(robot.goAwayFromFood[i])
                if self.project == "objectives_in_fitness_function":
                    if 'gotoFood'+index in names:
                        self.nodes['gotoFood'+index] = True
                        pset.addAction(robot.gotoFood[i])
                elif self.project == "multi_food_foraging_with_subbehaviours":
                    if 'gotoFood1'+index in names:
                        self.nodes['gotoFood1'+index] = True
                        pset.addAction(robot.gotoFood1[i])
                    if 'gotoFood2'+index in names:
                        self.nodes['gotoFood2'+index] = True
                        pset.addAction(robot.gotoFood2[i])
                    if 'gotoFood3'+index in names:
                        self.nodes['gotoFood3'+index] = True
                        pset.addAction(robot.gotoFood3[i])
                else:
                    if 'gotoFood'+index in names:
                        self.nodes['gotoFood'+index] = True
                        pset.addAction(robot.gotoFood[i])

        else:
            for node in actions:
                pset.addAction(robot.actions[node])

    def addUnpackedNodes(self, pset):

        primitives = ["seqm", "selm", "probm"]
        actions = ["stop", "f", "fl", "fr", "r", "rl", "rr"]
        conditions = ["ifInNest", "ifNestToLeft", "ifNestToRight",
                      "ifGotFood1", "ifOnFood1", "ifFoodToLeft1", "ifFoodToRight1",
                      "ifGotFood2", "ifOnFood2", "ifFoodToLeft2", "ifFoodToRight2",
                      "ifGotFood3", "ifOnFood3", "ifFoodToLeft3", "ifFoodToRight3",
                      "ifRobotToLeft", "ifRobotToRight"]

        robot = robotObject()

        robot.makeCompositionNodes(primitives)
        robot.makeTerminalNodes("conditions", conditions)
        robot.makeTerminalNodes("actions", actions)

        for i in range(3):
            self.nodes['selm'+str(i+2)] = True; pset.addPrimitive(robot.selm[i], i+2)
            self.nodes['seqm'+str(i+2)] = True; pset.addPrimitive(robot.seqm[i], i+2)
            self.nodes['probm'+str(i+2)] = True; pset.addPrimitive(robot.probm[i], i+2)

        for node in conditions:
            pset.addCondition(robot.conditions[node])

        for node in actions:
            pset.addAction(robot.actions[node])

    def getNodes(self):
        return self.nodes

class robotObject(object):

    def successd(): pass

    def makeCompositionNodes(self, nodes):

        for name in (nodes):
            _list = []
            setattr(robotObject, name, _list)
            for i in range(2,5):
                n = name+str(i)
                _method = self.make_method(n)
                setattr(robotObject, n, _method)
                _list.append(_method)

    def makeTerminalNodes(self, role, nodes):

        _dict = {}

        for name in (nodes):
            _method = self.make_method(name)
            setattr(robotObject, name, _method)
            _dict[name] = _method

        setattr(robotObject, role, _dict)

    def makeRepertoireNodes(self, nodes, repertoire_size):

        for name in (nodes):
            _list = []
            setattr(robotObject, name, _list)
            for i in range(repertoire_size):
                n = name+str(i+1)
                _method = self.make_method(n)
                setattr(robotObject, n, _method)
                _list.append(_method)

    def make_method(self, name):
        def _method(self): pass
        _method.__name__ = name
        return _method
