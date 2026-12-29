
def transform_data(cat_cols, num_cols, model, scale=False, dense=False):

    from sklearn.compose import ColumnTransformer
    from sklearn.impute import SimpleImputer
    from sklearn.preprocessing import OneHotEncoder, StandardScaler
    from sklearn.pipeline import Pipeline

    # Categorical Pipeline
    cat_pipeline = Pipeline([
        ('imputer', SimpleImputer(strategy='most_frequent')),
        ('encoder', OneHotEncoder(
            handle_unknown='ignore',
            sparse_output=not dense
        ))
    ])

    # Numerical Pipeline
    num_steps = [
        ('imputer', SimpleImputer(strategy='median'))
    ]

    if scale:
        num_steps.append(('scaler', StandardScaler()))

    num_pipeline = Pipeline(num_steps)

    # Combine both
    preprocessor = ColumnTransformer([
        ('cat', cat_pipeline, cat_cols),
        ('num', num_pipeline, num_cols)
    ])

    pipe = Pipeline([
        ('preprocessing', preprocessor),
        ('model', model)
    ])

    return pipe