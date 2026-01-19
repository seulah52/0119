import pandas as pd
import numpy as np

dict_data = {"a": 1, "b": 2, "c": 3}
series_data = pd.Series(dict_data)
print(type(series_data))
print(series_data)    #dtype: int64    #8bit

list_data = ["2026-01-19", 3.14, "abc", 100, True]
series_data = pd.Series(list_data)
print(type(series_data))
print(series_data)    #dtype: object   #64bit

dict_data={"c0": [1, 2, 3], "c1": [4, 5, 6], "c2": [7, 8, 9], "c3": [10, 11, 12], "c4": [13, 14, 15]}
df = pd.DataFrame(dict_data)
print(type(df))       #<class 'pandas.core.frame.DataFrame'>
print(df)    #dtype: int64   #8bit

# pandas 데이터 내용 확인
# .columns: 컬럼명 확인
# .head(): 상위 5개 행 확인, ()안에 숫자 넣어 개수 지정 가능
# .tail(): 하위 5개 행 확인, ()안에 숫자 넣어 개수 지정 가능
# .shape: 데이터프레임의 (행, 열) 크기 확인
# .info(): 데이터프레임 요약 정보 확인, 행과열의 크기, 컬럼명, 컬럼명 결측치 확인, 컬럼별 데이터 타입
# .type(): 데이터프레임의 타입 확인

#파일 불러오기
#읽기: read_형식명(), 쓰기: to_형식명()
# 형식: csv, 읽기: read_csv(), 쓰기: to_csv()
# 형식: excel, 읽기: read_excel(), 쓰기: to_excel()
# 형식: json, 읽기: read_json(), 쓰기: to_json()
# 형식: html, 읽기: read_html(), 쓰기: to_html()

# ./ 코드를 작성하고 있는 파일 위치 기준으로 하위 폴더로 접근    ./data/Titanic-Dataset.csv= pd.read_csv("data/Titanic-Dataset.csv")
# ../ 코드를 작성하고 있는 파일 위치 기준으로 상위 폴더로 접근   ../data/Titanic-Dataset.csv= pd.read_csv("../data/Titanic-Dataset.csv")

titanic= pd.read_csv("Titanic-Dataset.csv")  #경로 지정(코드를 작성하고 있는 파일 위치 기준으로 데이터가 있는 위치 지정)

print(titanic)
#      PassengerId  Survived  Pclass                                               Name     Sex   Age  SibSp  Parch            Ticket     Fare Cabin Embarked
# 0              1         0       3                            Braund, Mr. Owen Harris    male  22.0      1      0         A/5 21171   7.2500   NaN        S
# 1              2         1       1  Cumings, Mrs. John Bradley (Florence Briggs Th...  female  38.0      1      0          PC 17599  71.2833   C85        C
# 2              3         1       3                             Heikkinen, Miss. Laina  female  26.0      0      0  STON/O2. 3101282   7.9250   NaN        S
# 3              4         1       1       Futrelle, Mrs. Jacques Heath (Lily May Peel)  female  35.0      1      0            113803  53.1000  C123        S
# 4              5         0       3                           Allen, Mr. William Henry    male  35.0      0      0            373450   8.0500   NaN        S
# ..           ...       ...     ...                                                ...     ...   ...    ...    ...               ...      ...   ...      ...
# 886          887         0       2                              Montvila, Rev. Juozas    male  27.0      0      0            211536  13.0000   NaN        S
# 887          888         1       1                       Graham, Miss. Margaret Edith  female  19.0      0      0            112053  30.0000   B42        S
# 888          889         0       3           Johnston, Miss. Catherine Helen "Carrie"  female   NaN      1      2        W./C. 6607  23.4500   NaN        S
# 889          890         1       1                              Behr, Mr. Karl Howell    male  26.0      0      0            111369  30.0000  C148        C
# 890          891         0       3                                Dooley, Mr. Patrick    male  32.0      0      0            370376   7.7500   NaN        Q
# [891 rows x 12 columns]

print(titanic.columns)   #컬럼명만 확인
# Index(['PassengerId', 'Survived', 'Pclass', 'Name', 'Sex', 'Age', 'SibSp',
#        'Parch', 'Ticket', 'Fare', 'Cabin', 'Embarked'],
#       dtype='object')

print(titanic.head())    #상위 5개 행 확인
#    PassengerId  Survived  Pclass                                               Name     Sex   Age  SibSp  Parch            Ticket     Fare Cabin Embarked
# 0            1         0       3                            Braund, Mr. Owen Harris    male  22.0      1      0         A/5 21171   7.2500   NaN        S
# 1            2         1       1  Cumings, Mrs. John Bradley (Florence Briggs Th...  female  38.0      1      0          PC 17599  71.2833   C85        C
# 2            3         1       3                             Heikkinen, Miss. Laina  female  26.0      0      0  STON/O2. 3101282   7.9250   NaN        S
# 3            4         1       1       Futrelle, Mrs. Jacques Heath (Lily May Peel)  female  35.0      1      0            113803  53.1000  C123        S
# 4            5         0       3                           Allen, Mr. William Henry    male  35.0      0      0            373450   8.0500   NaN        S

print(titanic.tail(3))   #하위 3개 행 확인
#      PassengerId  Survived  Pclass                                      Name     Sex   Age  SibSp  Parch      Ticket   Fare Cabin Embarked
# 888          889         0       3  Johnston, Miss. Catherine Helen "Carrie"  female   NaN      1      2  W./C. 6607  23.45   NaN        S
# 889          890         1       1                     Behr, Mr. Karl Howell    male  26.0      0      0      111369  30.00  C148        C
# 890          891         0       3                       Dooley, Mr. Patrick    male  32.0      0      0      370376   7.75   NaN        Q

print(titanic.shape)    #행과 열의 크기 확인
# (891, 12)

print(titanic.info())   #데이터프레임 요약 정보 확인
# <class 'pandas.core.frame.DataFrame'>
# RangeIndex: 891 entries, 0 to 890
# Data columns (total 12 columns):
#  #   Column       Non-Null Count  Dtype
# ---  ------       --------------  -----
#  0   PassengerId  891 non-null    int64
#  1   Survived     891 non-null    int64
#  2   Pclass       891 non-null    int64
#  3   Name         891 non-null    object
#  4   Sex          891 non-null    object
#  5   Age          714 non-null    float64
#  6   SibSp        891 non-null    int64
#  7   Parch        891 non-null    int64
#  8   Ticket       891 non-null    object
#  9   Fare         891 non-null    float64
#  10  Cabin        204 non-null    object
#  11  Embarked     889 non-null    object
# dtypes: float64(2), int64(5), object(5)
# memory usage: 83.7+ KB
# None

print(type(titanic))    #데이터프레임의 타입 확인
# <class 'pandas.core.frame.DataFrame'>

#pandas에서 특정 열(컬럼) 선택하는 방법

# #열 1개 선택= Series 객체 반환
# 데이터프레임의 열 데이터 1개만 선택할때 2가지 방식
# 1) 대괄호[] 안에 열 이름을 따옴표로 함께 입력
names= titanic["Name"]
print(names.head())
# 0                              Braund, Mr. Owen Harris
# 1    Cumings, Mrs. John Bradley (Florence Briggs Th...
# 2                               Heikkinen, Miss. Laina
# 3         Futrelle, Mrs. Jacques Heath (Lily May Peel)
# 4                             Allen, Mr. William Henry
# Name: Name, dtype: object
print(type(names))   #<class 'pandas.core.series.Series'>
print(names.shape)   #(891,)

# 2) 점(.) 다음에 열 이름 입력
names= titanic.Name
print(names.head())
# 0                              Braund, Mr. Owen Harris
# 1    Cumings, Mrs. John Bradley (Florence Briggs Th...
# 2                               Heikkinen, Miss. Laina
# 3         Futrelle, Mrs. Jacques Heath (Lily May Peel)
# 4                             Allen, Mr. William Henry
# Name: Name, dtype: object


# 열 n개 선택= 데이터프레임 객체 반환
# 데이터프레임의 열 데이터 n개 선택할때 1가지 방식
# 1) 이중대괄호[[]] 안에 열 이름을 따옴표로 함께 입력
double_columns= titanic[["Sex", "Age"]]
print(double_columns.head())
#    Pclass   Age
# 0       3  22.0
# 1       1  38.0
# 2       3  26.0
# 3       1  35.0
# 4       3  35.0
print(type(double_columns))   #<class 'pandas.core.frame.DataFrame'>
print(double_columns.shape)   #(891, 2)

#***만약 열 1개를 데이터프레임 객체로 추출하려면 이중대괄호[[]] 사용 가능


# pandas 데이터 필터링

# 1) boolean indexing: True 값을 가진 행만 추출
# 2) .isin(): 각각의 요소가 데이터프레임 또는 시리즈에 포함되는지 여부를 확인하여 불리언 시리즈 반환 True/False
# 3) .isna: 결측값은 True, 결측값이 아니면 False 반환
# 4) .notna: 결측값은 False, 결측값이 아니면 True 반환

print(double_columns["Age"] > 35)   #Age 열에서 35 초과하는지 여부 확인
# 0      False
# 1       True
# 2      False
# 3      False
# 4      False
#        ...
# 886    False
# 887    False
# 888    False
# 889    False
# 890    False
# Name: Age, Length: 891, dtype: bool

above35= double_columns[double_columns["Age"] > 35]   #너무 길어서 above35라는 변수로 잡기
print(above35.head())      #True 값만 출력됨
#     Pclass   Age
# 1        1  38.0
# 6        1  54.0
# 11       1  58.0
# 13       3  39.0
# 15       2  55.0

#성별 남자만 추출
sex_m= double_columns[double_columns["Sex"] == "male"]
print(sex_m.head())
#     Sex   Age
# 0  male  22.0
# 4  male  35.0
# 5  male   NaN
# 6  male  54.0
# 7  male   2.0


#Pclass 1만 추출
print(titanic.head())    #원본
#    PassengerId  Survived  Pclass                                               Name     Sex   Age  SibSp  Parch            Ticket     Fare Cabin Embarked
# 0            1         0       3                            Braund, Mr. Owen Harris    male  22.0      1      0         A/5 21171   7.2500   NaN        S
# 1            2         1       1  Cumings, Mrs. John Bradley (Florence Briggs Th...  female  38.0      1      0          PC 17599  71.2833   C85        C
# 2            3         1       3                             Heikkinen, Miss. Laina  female  26.0      0      0  STON/O2. 3101282   7.9250   NaN        S
# 3            4         1       1       Futrelle, Mrs. Jacques Heath (Lily May Peel)  female  35.0      1      0            113803  53.1000  C123        S
# 4            5         0       3                           Allen, Mr. William Henry    male  35.0      0      0            373450   8.0500   NaN        S
class_1= titanic[titanic["Pclass"].isin([1])]
print(class_1.head())    #1인 열만 추출
#     PassengerId  Survived  Pclass                                               Name     Sex   Age  SibSp  Parch    Ticket     Fare Cabin Embarked
# 1             2         1       1  Cumings, Mrs. John Bradley (Florence Briggs Th...  female  38.0      1      0  PC 17599  71.2833   C85        C
# 3             4         1       1       Futrelle, Mrs. Jacques Heath (Lily May Peel)  female  35.0      1      0    113803  53.1000  C123        S
# 6             7         0       1                            McCarthy, Mr. Timothy J    male  54.0      0      0     17463  51.8625   E46        S
# 11           12         1       1                           Bonnell, Miss. Elizabeth  female  58.0      0      0    113783  26.5500  C103        S
# 23           24         1       1                       Sloper, Mr. William Thompson    male  28.0      0      0    113788  35.5000    A6        S


#20세 이상 40세 이하 추출
print(double_columns.head())   #원본
#       Sex   Age
# 0    male  22.0
# 1  female  38.0
# 2  female  26.0
# 3  female  35.0
# 4    male  35.0
age2040= double_columns[double_columns["Age"].isin(np.arange(20, 41))]    #20이상 40이하만 추출
print(age2040.head())
#       Sex   Age
# 0    male  22.0
# 1  female  38.0
# 2  female  26.0
# 3  female  35.0
# 4    male  35.0

print(double_columns.head(7))
#       Sex   Age
# 0    male  22.0
# 1  female  38.0
# 2  female  26.0
# 3  female  35.0
# 4    male  35.0
# 5    male   NaN
# 6    male  54.0

class_2= double_columns["Age"].isna()   #isna()
print(class_2.head(7))     #비어있는 셀 True로 반환
# 0    False
# 1    False
# 2    False
# 3    False
# 4    False
# 5     True
# 6    False
# Name: Age, dtype: bool

class_3= double_columns["Age"].notna()   #notna
print(class_3.head(7))     #비어있는 셀 False로 반환
# 0     True
# 1     True
# 2     True
# 3     True
# 4     True
# 5    False
# 6     True
# Name: Age, dtype: bool

# 결측 값을 제거한 누락되지 않은 값을 확인
# 행제거
print(double_columns.head(10))    #원본
#       Sex   Age
# 0    male  22.0
# 1  female  38.0
# 2  female  26.0
# 3  female  35.0
# 4    male  35.0
# 5    male   NaN
# 6    male  54.0
# 7    male   2.0
# 8  female  27.0
# 9  female  14.0

age5= double_columns[double_columns["Age"].notna()]   #notna
print(age5.head(10))
#        Sex   Age
# 0     male  22.0
# 1   female  38.0
# 2   female  26.0
# 3   female  35.0
# 4     male  35.0
# 6     male  54.0
# 7     male   2.0
# 8   female  27.0
# 9   female  14.0
# 10  female   4.0


#결측치 제거
# .dropna(axis=0) == .dropna() : 결측 값들이 들어있는 행 전체 삭제
# .dropna(axis=1) : 결측 값들이 들어있는 열 전체 삭제

print(titanic.head())
#    PassengerId  Survived  Pclass                                               Name     Sex   Age  SibSp  Parch            Ticket     Fare Cabin Embarked
# 0            1         0       3                            Braund, Mr. Owen Harris    male  22.0      1      0         A/5 21171   7.2500   NaN        S
# 1            2         1       1  Cumings, Mrs. John Bradley (Florence Briggs Th...  female  38.0      1      0          PC 17599  71.2833   C85        C
# 2            3         1       3                             Heikkinen, Miss. Laina  female  26.0      0      0  STON/O2. 3101282   7.9250   NaN        S
# 3            4         1       1       Futrelle, Mrs. Jacques Heath (Lily May Peel)  female  35.0      1      0            113803  53.1000  C123        S
# 4            5         0       3                           Allen, Mr. William Henry    male  35.0      0      0            373450   8.0500   NaN        S

print(titanic.dropna())
#      PassengerId  Survived  Pclass                                               Name     Sex   Age  SibSp  Parch    Ticket     Fare        Cabin Embarked
# 1              2         1       1  Cumings, Mrs. John Bradley (Florence Briggs Th...  female  38.0      1      0  PC 17599  71.2833          C85        C
# 3              4         1       1       Futrelle, Mrs. Jacques Heath (Lily May Peel)  female  35.0      1      0    113803  53.1000         C123        S
# 6              7         0       1                            McCarthy, Mr. Timothy J    male  54.0      0      0     17463  51.8625          E46        S
# 10            11         1       3                    Sandstrom, Miss. Marguerite Rut  female   4.0      1      1   PP 9549  16.7000           G6        S
# 11            12         1       1                           Bonnell, Miss. Elizabeth  female  58.0      0      0    113783  26.5500         C103        S
# ..           ...       ...     ...                                                ...     ...   ...    ...    ...       ...      ...          ...      ...
# 871          872         1       1   Beckwith, Mrs. Richard Leonard (Sallie Monypeny)  female  47.0      1      1     11751  52.5542          D35        S
# 872          873         0       1                           Carlsson, Mr. Frans Olof    male  33.0      0      0       695   5.0000  B51 B53 B55        S
# 879          880         1       1      Potter, Mrs. Thomas Jr (Lily Alexenia Wilson)  female  56.0      0      1     11767  83.1583          C50        C
# 887          888         1       1                       Graham, Miss. Margaret Edith  female  19.0      0      0    112053  30.0000          B42        S
# 889          890         1       1                              Behr, Mr. Karl Howell    male  26.0      0      0    111369  30.0000         C148        C
# [183 rows x 12 columns]

print(titanic.dropna(axis=1).head())
#    PassengerId  Survived  Pclass                                               Name     Sex  SibSp  Parch            Ticket     Fare
# 0            1         0       3                            Braund, Mr. Owen Harris    male      1      0         A/5 21171   7.2500
# 1            2         1       1  Cumings, Mrs. John Bradley (Florence Briggs Th...  female      1      0          PC 17599  71.2833
# 2            3         1       3                             Heikkinen, Miss. Laina  female      0      0  STON/O2. 3101282   7.9250
# 3            4         1       1       Futrelle, Mrs. Jacques Heath (Lily May Peel)  female      1      0            113803  53.1000
# 4            5         0       3                           Allen, Mr. William Henry    male      0      0            373450   8.0500


#pandas 이름과 인덱스로 특정 행과 열 선택
#.loc[]: 행이름과 열 이름 사용     #DataFrame객체.loc[행이름, 열이름]
#.iloc[]: 행번호, 열번호 사용      #DataFrame객체.iloc[행번호, 열번호]

name35= titanic.loc[titanic["Age"]>=35, ["Name", "Age"]]
print(name35.head())     #조건에 만족하는 열의 이름과 나이만 추출됨
#                                                  Name   Age
# 1   Cumings, Mrs. John Bradley (Florence Briggs Th...  38.0
# 3        Futrelle, Mrs. Jacques Heath (Lily May Peel)  35.0
# 4                            Allen, Mr. William Henry  35.0
# 6                             McCarthy, Mr. Timothy J  54.0
# 11                           Bonnell, Miss. Elizabeth  58.0


name35.iloc[[1, 2, 3], 0] = "No name"
print(name35.head())
#                                                  Name   Age
# 1   Cumings, Mrs. John Bradley (Florence Briggs Th...  38.0
# 3                                             No name  35.0
# 4                                             No name  35.0
# 6                                             No name  54.0
# 11                           Bonnell, Miss. Elizabeth  58.0


#pandas 데이터 통계
# .mean(): 평균값      #빈 열 빼고 수치가 입력되어 있는 값들의 평균
# .median(): 중앙값
# .describe(): 다양한 통계량 요약   # mean, std, imn, max, 25%, 50%, 75% 등
# .agg(): 여러개의 열에 다양한 함수 적용
# group.객체.agg([함수1, 함수2, 함수3,...]): 모든 열에 여러 함수를 매핑
# group.객체.agg(["열1": 함수1, "열2": 함수2, "열3": 함수3,...]): 각 열마다 다른 함수를 매핑
# .groupby(): 그룹별 집계
# .vlaue_counts(): 값의 개수

#평균 나이 구하기
print("-----평균 나이-----")
print(titanic["Age"].mean())
# -----평균 나이-----
# 29.69911764705882

#중앙 나이 구하기
print("-----중앙값-----")
print(titanic["Age"].median())
# -----중앙값-----
# 28.0

#다양한 통계량 요약
print("-----다양한 통계량 요약-----")
print(titanic.describe())
#        PassengerId    Survived      Pclass         Age       SibSp       Parch        Fare
# count   891.000000  891.000000  891.000000  714.000000  891.000000  891.000000  891.000000
# mean    446.000000    0.383838    2.308642   29.699118    0.523008    0.381594   32.204208
# std     257.353842    0.486592    0.836071   14.526497    1.102743    0.806057   49.693429
# min       1.000000    0.000000    1.000000    0.420000    0.000000    0.000000    0.000000
# 25%     223.500000    0.000000    2.000000   20.125000    0.000000    0.000000    7.910400
# 50%     446.000000    0.000000    3.000000   28.000000    0.000000    0.000000   14.454200
# 75%     668.500000    1.000000    3.000000   38.000000    1.000000    0.000000   31.000000
# max     891.000000    1.000000    3.000000   80.000000    8.000000    6.000000  512.329200

#모든 열에 동일한 함수 적용
print("-----나이와 요금의 평균 및 표준편차-----")
print(titanic[["Age", "Fare"]].agg(["mean", "std"]))
# -----나이와 요금의 평균 및 표준편차-----
#             Age       Fare
# mean  29.699118  32.204208
# std   14.526497  49.693429

#열별 사용자 집계
print("-----열별 사용자 집계-----")
agg_dict={
    "Age": ["min", "max", "mean"],
    "Fare": ["median", "sum"]
}
print(titanic.agg(agg_dict))
# -----열별 사용자 집계-----
#               Age        Fare
# min      0.420000         NaN
# max     80.000000         NaN
# mean    29.699118         NaN
# median        NaN     14.4542
# sum           NaN  28693.9493

#성별 기준
print("-----성별 기준으로 평균 나이 및 요금-----")       
print(titanic.groupby("Sex")[["Age", "Fare"]].mean())
#               Age       Fare
# Sex
# female  27.915709  44.479818
# male    30.726645  25.523893

#객실 등급
print("-----객석 등급-----")
print(titanic["Pclass"].value_counts())
# -----객석 등급-----
# Pclass
# 3    491
# 1    216
# 2    184
# Name: count, dtype: int64

#성별 인원수
print("-----성별 인원수-----")
print(titanic["Sex"].value_counts())
# Sex
# male      577
# female    314
# Name: count, dtype: int64

#새로운 열 생성
print("-----새로운 열 country 생성 USA-----")
titanic["Country"]="USA"
print(titanic)
#      PassengerId  Survived  Pclass                                               Name     Sex   Age  SibSp  Parch            Ticket     Fare Cabin Embarked Country
# 0              1         0       3                            Braund, Mr. Owen Harris    male  22.0      1      0         A/5 21171   7.2500   NaN        S     USA
# 1              2         1       1  Cumings, Mrs. John Bradley (Florence Briggs Th...  female  38.0      1      0          PC 17599  71.2833   C85        C     USA
# 2              3         1       3                             Heikkinen, Miss. Laina  female  26.0      0      0  STON/O2. 3101282   7.9250   NaN        S     USA
# 3              4         1       1       Futrelle, Mrs. Jacques Heath (Lily May Peel)  female  35.0      1      0            113803  53.1000  C123        S     USA
# 4              5         0       3                           Allen, Mr. William Henry    male  35.0      0      0            373450   8.0500   NaN        S     USA
# ..           ...       ...     ...                                                ...     ...   ...    ...    ...               ...      ...   ...      ...     ...
# 886          887         0       2                              Montvila, Rev. Juozas    male  27.0      0      0            211536  13.0000   NaN        S     USA
# 887          888         1       1                       Graham, Miss. Margaret Edith  female  19.0      0      0            112053  30.0000   B42        S     USA
# 888          889         0       3           Johnston, Miss. Catherine Helen "Carrie"  female   NaN      1      2        W./C. 6607  23.4500   NaN        S     USA
# 889          890         1       1                              Behr, Mr. Karl Howell    male  26.0      0      0            111369  30.0000  C148        C     USA
# 890          891         0       3                                Dooley, Mr. Patrick    male  32.0      0      0            370376   7.7500   NaN        Q     USA
# [891 rows x 13 columns]


#기존의 열을 계산해서 새로운 열을 추가
print("-----기존의 열을 계산해서 새로운 열을 추가-----")
titanic["Newage"]= titanic["Age"] +10
print(titanic)
# -----기존의 열을 계산해서 새로운 열을 추가-----
#      PassengerId  Survived  Pclass                                               Name     Sex   Age  SibSp  Parch            Ticket     Fare Cabin Embarked Country  Newage
# 0              1         0       3                            Braund, Mr. Owen Harris    male  22.0      1      0         A/5 21171   7.2500   NaN        S     USA    32.0       
# 1              2         1       1  Cumings, Mrs. John Bradley (Florence Briggs Th...  female  38.0      1      0          PC 17599  71.2833   C85        C     USA    48.0       
# 2              3         1       3                             Heikkinen, Miss. Laina  female  26.0      0      0  STON/O2. 3101282   7.9250   NaN        S     USA    36.0       
# 3              4         1       1       Futrelle, Mrs. Jacques Heath (Lily May Peel)  female  35.0      1      0            113803  53.1000  C123        S     USA    45.0       
# 4              5         0       3                           Allen, Mr. William Henry    male  35.0      0      0            373450   8.0500   NaN        S     USA    45.0       
# ..           ...       ...     ...                                                ...     ...   ...    ...    ...               ...      ...   ...      ...     ...     ...       
# 886          887         0       2                              Montvila, Rev. Juozas    male  27.0      0      0            211536  13.0000   NaN        S     USA    37.0       
# 887          888         1       1                       Graham, Miss. Margaret Edith  female  19.0      0      0            112053  30.0000   B42        S     USA    29.0       
# 888          889         0       3           Johnston, Miss. Catherine Helen "Carrie"  female   NaN      1      2        W./C. 6607  23.4500   NaN        S     USA     NaN       
# 889          890         1       1                              Behr, Mr. Karl Howell    male  26.0      0      0            111369  30.0000  C148        C     USA    36.0       
# 890          891         0       3                                Dooley, Mr. Patrick    male  32.0      0      0            370376   7.7500   NaN        Q     USA    42.0       
# [891 rows x 14 columns]

#20세 미만이면 child, 아니면 adult
print("-----20세 미만이면 child, 아니면 adult-----")
titanic["Age_group"]="Adult"
titanic.loc[titanic["Age"]<20, "Age_group"]="Child"
print(titanic)
#      PassengerId  Survived  Pclass                                               Name     Sex   Age  SibSp  ...            Ticket     Fare  Cabin Embarked Country Newage  Age_group
# 0              1         0       3                            Braund, Mr. Owen Harris    male  22.0      1  ...         A/5 21171   7.2500    NaN        S     USA   32.0      Adult
# 1              2         1       1  Cumings, Mrs. John Bradley (Florence Briggs Th...  female  38.0      1  ...          PC 17599  71.2833    C85        C     USA   48.0      Adult
# 2              3         1       3                             Heikkinen, Miss. Laina  female  26.0      0  ...  STON/O2. 3101282   7.9250    NaN        S     USA   36.0      Adult
# 3              4         1       1       Futrelle, Mrs. Jacques Heath (Lily May Peel)  female  35.0      1  ...            113803  53.1000   C123        S     USA   45.0      Adult
# 4              5         0       3                           Allen, Mr. William Henry    male  35.0      0  ...            373450   8.0500    NaN        S     USA   45.0      Adult
# ..           ...       ...     ...                                                ...     ...   ...    ...  ...               ...      ...    ...      ...     ...    ...        ...
# 886          887         0       2                              Montvila, Rev. Juozas    male  27.0      0  ...            211536  13.0000    NaN        S     USA   37.0      Adult
# 887          888         1       1                       Graham, Miss. Margaret Edith  female  19.0      0  ...            112053  30.0000    B42        S     USA   29.0      Child
# 888          889         0       3           Johnston, Miss. Catherine Helen "Carrie"  female   NaN      1  ...        W./C. 6607  23.4500    NaN        S     USA    NaN      Adult
# 889          890         1       1                              Behr, Mr. Karl Howell    male  26.0      0  ...            111369  30.0000   C148        C     USA   36.0      Adult
# 890          891         0       3                                Dooley, Mr. Patrick    male  32.0      0  ...            370376   7.7500    NaN        Q     USA   42.0      Adult


#데이터프레임의 가장 마지막 인덱스 확인후 행 추가
new_index= len(titanic)
print(new_index)    #891
print(titanic.tail())
#      PassengerId  Survived  Pclass                                      Name     Sex   Age  SibSp  Parch      Ticket   Fare Cabin Embarked Country  Newage Age_group
# 886          887         0       2                     Montvila, Rev. Juozas    male  27.0      0      0      211536  13.00   NaN        S     USA    37.0     Adult
# 887          888         1       1              Graham, Miss. Margaret Edith  female  19.0      0      0      112053  30.00   B42        S     USA    29.0     Child
# 888          889         0       3  Johnston, Miss. Catherine Helen "Carrie"  female   NaN      1      2  W./C. 6607  23.45   NaN        S     USA     NaN     Adult
# 889          890         1       1                     Behr, Mr. Karl Howell    male  26.0      0      0      111369  30.00  C148        C     USA    36.0     Adult
# 890          891         0       3                       Dooley, Mr. Patrick    male  32.0      0      0      370376   7.75   NaN        Q     USA    42.0     Adult


# 한행만 넣으려면 리스트, 여러개 넣으려면 데이터프레임
titanic.loc[new_index]= [992, 1, 1, "lee", "female", 28, 0, 0, "Pc123", 50.0, "C123", "S", "USA", 38, "Adult"]
new_data= pd.DataFrame({
    "Name": ["Alice", "Bob"],
    "Age": [22, 30],
    "Sex": ["female", "male"],
    "Survived": [1,0],
})
titanic= pd.concat([titanic, new_data], ignore_index=True)
print(titanic.tail())
#      PassengerId  Survived  Pclass                   Name     Sex   Age  SibSp  Parch  Ticket   Fare Cabin Embarked Country  Newage Age_group
# 889        890.0         1     1.0  Behr, Mr. Karl Howell    male  26.0    0.0    0.0  111369  30.00  C148        C     USA    36.0     Adult
# 890        891.0         0     3.0    Dooley, Mr. Patrick    male  32.0    0.0    0.0  370376   7.75   NaN        Q     USA    42.0     Adult
# 891        992.0         1     1.0                    lee  female  28.0    0.0    0.0   Pc123  50.00  C123        S     USA    38.0     Adult
# 892          NaN         1     NaN                  Alice  female  22.0    NaN    NaN     NaN    NaN   NaN      NaN     NaN     NaN       NaN
# 893          NaN         0     NaN                    Bob    male  30.0    NaN    NaN     NaN    NaN   NaN      NaN     NaN     NaN       NaN

# titanic["Name"].str.startswith("Sa")   #문자열 데이터가 Sa로 시작하는 자료. 숫자라면 문자로 바꿔줘야함(str)
# titanic[titanic["Age"].astype(str).srt.startswith("2")]
# titanic[titanic["Age"].astype(str).srt.startswith("^82")]
