import pandas as pd
url='https://archive.ics.uci.edu/ml/machine-learning-databases/adult/adult.data'

 

base=pd.read_csv(url)

 

previsores=base.iloc[:,0:14].values
classe=base.iloc[:,:14].values
    
from sklearn.preprocessing import LabelEncoder
labelencoder_previsores = LabelEncoder()
previsores[:, 1] = labelencoder_previsores.fit_transform(previsores[:, 1])
previsores[:, 3] = labelencoder_previsores.fit_transform(previsores[:, 3])
previsores[:, 5] = labelencoder_previsores.fit_transform(previsores[:, 5])
previsores[:, 6] = labelencoder_previsores.fit_transform(previsores[:, 6])
previsores[:, 7] = labelencoder_previsores.fit_transform(previsores[:, 7])
previsores[:, 8] = labelencoder_previsores.fit_transform(previsores[:, 8])
previsores[:, 9] = labelencoder_previsores.fit_transform(previsores[:, 9])
previsores[:, 13] = labelencoder_previsores.fit_transform(previsores[:, 13])

 

#padronização de atributos, para não os valores mais altos ou baixos de atributos não interferam na análise dos dados.
from sklearn.preprocessing import StandardScaler
scaler=StandardScaler()
previsores=scaler.fit_transform(previsores)

 


from sklearn.model_selection import train_test_split
previsores_treinamento, previsores_teste, classe_treinamento, classe_teste=train_test_split(previsores, classe, test_size=0.3, random_state=0)

from sklearn.decomposition import PCA
pca=PCA(n_compositions = 5)
previsores_treinamento = pca.fit_transform(previsores_treinamento)
previsores_teste = pca.fit_transform(previsores_teste)

componentes= pca.explained_variance_ratio_

from sklearn.ensemble import RandomForestClassifier
classificador=RandomForestClassifier(n_estimators=200,criterion='entropy', random_state=0)
classificador.fit_transform(previsores_treinamento, classe_treinamento)
previsores = classificador.predict(previsores_teste)

from sklearn.metrics import confusion_matrix, accuracy_score
acuracia=accuracy_score(classe_teste,previsoes)
matriz=confusion_matrix(classe_teste, previsoes)
precisao=precision_score(classe_teste, previsoes)
sensibilidade=recall_score(classe_teste, previsoes)
import collections
collections.Counter(classe)