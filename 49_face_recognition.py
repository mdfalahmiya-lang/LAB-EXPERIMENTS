# Face Recognition using a Pre-trained Model
# To detect and recognise faces using a pre-trained face recognition model.

# NOTE: needs "pip install face_recognition" and your own photos known_person.jpg and test.jpg

import face_recognition

if __name__ == "__main__":
    # 1. Learn the known face (one clear photo of the person)
    known_image = face_recognition.load_image_file('known_person.jpg')
    known_encoding = face_recognition.face_encodings(known_image)[0]    # 128-d vector from a pre-trained CNN

    # 2. Detect and recognise faces in a test photo
    test_image = face_recognition.load_image_file('test.jpg')
    locations = face_recognition.face_locations(test_image)
    encodings = face_recognition.face_encodings(test_image, locations)

    print('Faces found:', len(locations))
    for (top, right, bottom, left), enc in zip(locations, encodings):
        match = face_recognition.compare_faces([known_encoding], enc, tolerance=0.6)[0]
        dist = face_recognition.face_distance([known_encoding], enc)[0]
        name = 'Known person' if match else 'Unknown'
        print(f'Face at (top={top}, right={right}, bottom={bottom}, left={left}) -> {name} (distance {dist:.2f})')
